import os
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from args_conf import parser

from utils.prepare_dataset.split_corpus import split_corpus


DATASETS_DIST = ""
DATASET_ARCHIVE_PATH = ""

def main():
    """
    Iterate through all files inside dataset_archived, split each line into
    sentences, and save the sentences for each source file as {file name}.txt
    (one sentence per line).

    @auther HUiLAA
    @TODO: reduce the complexity problem
    """
    os.makedirs(DATASETS_DIST, exist_ok=True)

    for path in Path(DATASET_ARCHIVE_PATH).rglob("*"):
        if not path.is_file():
            continue

        with open(path, encoding="utf-8") as file:

            book_sentences = []
            book_dist = Path(f"{DATASETS_DIST}/{path.stem}.txt")

            if book_dist.is_file():
                print(f"{book_dist.name} already exists. Skipping.")
                continue

            print(f"processing {path.name}")
            for raw_line in file:
                book_sentences.extend(split_corpus(raw_line))

            # filter books that have less than 200 sample
            # This will ensure better evaluation
            if len(book_sentences) < 200:
                print(f"No records found in {path.name} or completely filterd. Skipping.")
                continue

            book_dist.write_text("\n".join(book_sentences) + "\n", encoding="utf-8")
            print(f"Saved {len(book_sentences):,} sentences to {book_dist}")



def get_dataset_paths(args) -> tuple[Path, Path]:
    """
    Resolve the input dataset and output directory.
    """
    dataset_dir = Path(args.target_dir).resolve()

    if not dataset_dir.is_dir():
        parser.error(f"Target directory does not exist: {dataset_dir}")

    output_dir = Path("datasets") / "shamela"

    return dataset_dir, output_dir


if __name__ == "__main__":
    args = parser.parse_args()

    DATASET_ARCHIVE_PATH, DATASETS_DIST = get_dataset_paths(args)

    if args.verbose:
        class NullDevice:
            def write(self, s):
                pass

            def flush(self, s):
                pass
        # Redirect stdout to NullDevice
        sys.stdout = NullDevice()

    main()