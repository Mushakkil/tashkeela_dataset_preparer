import hashlib
import json
import random
import shutil
import unicodedata
from collections import Counter
from os import path
from pathlib import Path
from sys import exit

import pandas as pd
from pyarabic import araby


DATASET_NAME = "Sadeed_Tashkeela"
# This tool lives in the dataset-preparer submodule, nested 4 levels under the
# main Mushakkil repo root: dataset-preparer/preprocessing -> dataset-preparer
# -> dataset-prep -> tools -> repo root. Assumes the submodule is checked out
# in place (not used standalone) when running this particular script.
DATASET_DIR = path.join(path.dirname(__file__), "../../../../datasets", DATASET_NAME)
PROCESSED_DIR = Path(path.join(DATASET_DIR, "processed"))

TRAIN_PATH = path.join(DATASET_DIR, "train.csv")
TEST_PATH = path.join(DATASET_DIR, "test.csv")

CHUNKSIZE = 50_000

# From notebooks/sadeed_tashkeela_eda.ipynb's summary cell (train.csv, 1,042,698 rows):
MAX_CHAR_LEN = 997  # char length p99
NON_ARABIC_DOMINANT_RATIO = 0.3  # matches the EDA notebook's outlier check
MIN_CHAR_FREQ = 100  # characters rarer than this in the corpus are treated as noise

# The Sadeed_Tashkeela source only ships train/test parquet shards, but the
# plan's training step needs a held-out validation split for early stopping
# and checkpointing. VAL_RATIO of the *books* (not individual sentences) in
# train.csv are carved out into "val" so a book's sentences never end up
# split across train and val.
VAL_RATIO = 0.1
VAL_SEED = 42

TASHKEEL = set(araby.TASHKEEL)


def main() -> None:
	# This script always rebuilds the processed dataset from scratch.
	for split in ("train", "val", "test"):
		split_dir = PROCESSED_DIR / split
		if split_dir.exists():
			shutil.rmtree(split_dir)
		split_dir.mkdir(parents=True, exist_ok=True)

	print("[1/3] Building character allowlist from train.csv ...")
	allowlist = build_char_allowlist(TRAIN_PATH)
	print(f"  {len(allowlist):,} characters allowed")

	print("[2/3] Cleaning train (carving out a val split by book) ...")
	diacritic_counts = Counter()
	train_stats = process_split(
		TRAIN_PATH, "train", allowlist, diacritic_counts, dedup=True, val_ratio=VAL_RATIO
	)

	print("[3/3] Cleaning test ...")
	# diacritic_vocab is built from train-only counts above, so test gets its
	# own throwaway counter rather than contributing to the vocab.
	test_stats = process_split(TEST_PATH, "test", allowlist, Counter(), dedup=False)

	char_vocab = build_char_vocab(allowlist)
	diacritic_vocab = build_diacritic_vocab(diacritic_counts)

	write_json(PROCESSED_DIR / "char_vocab.json", char_vocab)
	write_json(PROCESSED_DIR / "diacritic_vocab.json", diacritic_vocab)
	write_json(
		PROCESSED_DIR / "stats.json",
		{
			"max_char_len": MAX_CHAR_LEN,
			"non_arabic_dominant_ratio": NON_ARABIC_DOMINANT_RATIO,
			"min_char_freq": MIN_CHAR_FREQ,
			"n_char_vocab": len(char_vocab),
			"n_diacritic_vocab": len(diacritic_vocab),
			"train": train_stats,
			"test": test_stats,
		},
	)

	print("Done. Wrote processed dataset to", PROCESSED_DIR)


def is_arabic_letter(ch: str) -> bool:
	return "؀" <= ch <= "ۿ"


def build_char_allowlist(train_path: str) -> set[str]:
	"""
	Keep every Arabic-range character plus any other character seen often
	enough in `input` to be real text (punctuation/digits) rather than stray
	noise (per the EDA notebook's character-frequency table).
	"""
	counter = Counter()
	for chunk in pd.read_csv(
		train_path, chunksize=CHUNKSIZE, dtype=str, keep_default_na=False, usecols=["input"]
	):
		counter.update("".join(chunk["input"]))

	return {
		ch
		for ch, count in counter.items()
		if is_arabic_letter(ch) or ch == " " or count >= MIN_CHAR_FREQ
	}


def clean_output(text: str, allowlist: set[str]) -> str | None:
	text = unicodedata.normalize("NFC", text)
	text = araby.strip_tatweel(text)
	text = text.strip()

	if not text:
		return None
	if len(text) > MAX_CHAR_LEN:
		return None
	if not any(ch in TASHKEEL for ch in text):
		return None

	disallowed = sum(1 for ch in text if ch not in allowlist and ch not in TASHKEEL)
	if disallowed / len(text) > NON_ARABIC_DOMINANT_RATIO:
		return None

	return "".join(ch for ch in text if ch in allowlist or ch in TASHKEEL)


def extract_diacritic_labels(output_text: str) -> list[str]:
	"""
	Walk the diacritized text, attributing each run of tashkeel marks to the
	preceding base (non-tashkeel) character. Returns one label per base
	character: "" means "no diacritic", otherwise the literal mark run
	(e.g. shadda+fatha together).
	"""
	labels = []
	pending = ""
	saw_base = False
	for ch in output_text:
		if ch in TASHKEEL:
			pending += ch
		else:
			if saw_base:
				labels.append(pending)
			saw_base = True
			pending = ""
	if saw_base:
		labels.append(pending)

	return labels


def split_books_for_validation(book_names: list[str], val_ratio: float, seed: int) -> set[str]:
	"""
	Deterministically pick a whole-book subset for validation. Splitting by
	book (not by sentence) keeps related passages from the same book out of
	both splits at once, so val stays a genuine held-out signal.
	"""
	shuffled = sorted(book_names)  # sort first so shuffling doesn't depend on dict iteration order
	random.Random(seed).shuffle(shuffled)
	n_val = round(len(shuffled) * val_ratio)
	return set(shuffled[:n_val])


def process_split(
	src_path: str,
	split_name: str,
	allowlist: set[str],
	diacritic_counts: Counter,
	dedup: bool,
	val_ratio: float | None = None,
) -> dict:
	"""
	Clean every row, group the surviving sentences by book, and write one
	.txt file per book (one diacritized sentence per line — matching the
	Shamela pipeline's output format). The non-diacritized form isn't
	stored; it's derivable at training time via `araby.strip_tashkeel`.

	When val_ratio is set, a subset of books is redirected from split_name
	into a "val" split instead (see split_books_for_validation).
	"""
	stats = {"n_in": 0, "n_out": 0, "n_dropped_clean": 0, "n_dropped_dup": 0}
	seen_hashes = set()
	book_sentences: dict[str, list[str]] = {}

	for chunk in pd.read_csv(src_path, chunksize=CHUNKSIZE, dtype=str, keep_default_na=False):
		for row in chunk.itertuples(index=False):
			stats["n_in"] += 1

			cleaned = clean_output(row.output, allowlist)
			if cleaned is None:
				stats["n_dropped_clean"] += 1
				continue

			if dedup:
				digest = hashlib.md5(cleaned.encode("utf-8")).hexdigest()
				if digest in seen_hashes:
					stats["n_dropped_dup"] += 1
					continue
				seen_hashes.add(digest)

			diacritic_counts.update(extract_diacritic_labels(cleaned))

			book_sentences.setdefault(row.filename, []).append(cleaned)
			stats["n_out"] += 1

	val_books = (
		split_books_for_validation(list(book_sentences), val_ratio, VAL_SEED) if val_ratio else set()
	)

	split_counts: dict[str, dict[str, int]] = {}
	for filename, sentences in book_sentences.items():
		book_name = Path(filename).name  # guard against any path separators in the source field
		if not book_name.endswith(".txt"):
			book_name += ".txt"

		target_split = "val" if filename in val_books else split_name
		out_path = PROCESSED_DIR / target_split / book_name
		out_path.write_text("\n".join(sentences) + "\n", encoding="utf-8")

		counts = split_counts.setdefault(target_split, {"n_books": 0, "n_sentences": 0})
		counts["n_books"] += 1
		counts["n_sentences"] += len(sentences)

	stats["splits"] = split_counts
	return stats


def build_char_vocab(allowlist: set[str]) -> dict[str, int]:
	return {ch: i for i, ch in enumerate(sorted(allowlist))}


def build_diacritic_vocab(diacritic_counts: Counter) -> dict[str, int]:
	vocab = {"": 0}  # "no diacritic"
	for label, _ in diacritic_counts.most_common():
		if label not in vocab:
			vocab[label] = len(vocab)
	return vocab


def write_json(dist_path: Path, data: dict) -> None:
	with open(dist_path, "w", encoding="utf-8") as f:
		json.dump(data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
	exit(main())
