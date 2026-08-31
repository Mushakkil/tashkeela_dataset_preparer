import os
import re
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed

import pandas as pd

from args_conf import parser
from args_parse import get_dataset_paths

from utils.__init__ import (
    split_corpus, normalize_filename,
    preprocess, postprocess,
    strip_diacritics
)

DATASETS_DIST = ""
DATASET_ARCHIVE_PATH = ""

def main():
    """
    Iterate through all files inside dataset_archived
    process each file, pre-process it, then post-process each sentance
    create DataFrame for each file, then save it using the {file name}.csv

    @auther HUiLAA
    @TODO: reduce the complexity problem
    """
    datasets_dist = Path(DATASETS_DIST).resolve()
    os.makedirs(datasets_dist, exist_ok=True)

    archive_path = Path(DATASET_ARCHIVE_PATH).resolve()
    paths = [p for p in archive_path.rglob("*") if p.is_file()]

    # leave a single core free
    max_workers = max(1, (os.cpu_count() or 1) - 1)

    # Parallelization
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(process_book, p, datasets_dist): p
            for p in paths
        }
        for future in as_completed(futures):
            path = futures[future]
            try:
                result = future.result()
                if result:
                    print(result)
            except Exception as e:
                print(f"Failed on {path.name}: {e}")


def process_book(path: Path, datasets_dist: Path) -> str | None:
    if not path.is_file():
        return None
    
    book_name_normalized = normalize_filename(path.stem)
    book_database_dist = datasets_dist / f"{book_name_normalized}.csv"

    if book_database_dist.is_file():
        return f"{book_database_dist.name} already exists. Skipping."

    book_records = []
    with open(path, encoding="utf-8") as file:
        for raw_line in file:
            line = preprocess(raw_line)

            if not line:
                continue

            for sentence in split_corpus(line):
                sentence = postprocess(sentence)

                if not sentence:
                    continue

                book_records.append({
                    "filename": book_name_normalized,
                    "output": sentence,
                    "input": strip_diacritics(sentence),
                })

    if len(book_records) < 200:
        return f"No records found in {path.name} or completely filtered. Skipping."

    pd.DataFrame(book_records).to_csv(book_database_dist, index=False)
    return f"Saved {len(book_records):,} records to {book_database_dist}"

if __name__ == "__main__":
    args = parser.parse_args()

    DATASET_ARCHIVE_PATH, DATASETS_DIST = get_dataset_paths(args)

    if not args.verbose:
        class NullDevice:
            def write(self, s):
                pass

            def flush(self):
                pass
        # Redirect stdout to NullDevice
        sys.stdout = NullDevice()

    main()