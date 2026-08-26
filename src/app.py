import os
import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from args_conf import parser
import pandas as pd

from utils.prepare_dataset.preprocess import preprocess
from utils.prepare_dataset.postprocess import postprocess
from utils.prepare_dataset.split_corpus import split_corpus
from utils.str_normalizations.normalizers import normalize_filename, strip_diacritics
from downloader.downloader import get_dataset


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
    os.makedirs(DATASETS_DIST, exist_ok=True)

    for path in Path(DATASET_ARCHIVE_PATH).rglob("*"):
        if not path.is_file(): 
            continue

        with open(path, encoding="utf-8") as file:

            book_records = []
            book_name_normalized = normalize_filename(path.stem)
            book_database_dist = Path(f"{DATASETS_DIST}/{book_name_normalized}.csv")

            if book_database_dist.is_file():
                print(f"{book_database_dist.name} already exists. Skipping.")
                continue
            
            print(f"processing {path.name}")
            for raw_line in file:
                line = preprocess(raw_line)

                if not line:
                    continue

                sentences = split_corpus(line)
                for sentence in sentences:
                    sentence = postprocess(sentence)

                    if not sentence:
                        continue
                    
                    book_records.append({
                        "FILENAME": f"{book_name_normalized}",
                        "DIACRRITIC": sentence,
                        "NON_DIACRRITIC": strip_diacritics(sentence)
                    })
            
            # filter books that have less than 200 sample
            # This will ensure better evaluation
            if not book_records or len(book_records) < 200:
                print(f"No records found in {path.name} or completely filterd. Skipping.")
                continue
            

            pd.DataFrame(book_records).to_csv(
                book_database_dist,
                index=False,
            )
            print(f"Saved {len(book_records):,} records to {book_database_dist}")



def get_dataset_paths(args) -> tuple[Path, Path]:
    """
    Resolve the input dataset and output directory.
    """
    if args.download_tashkela and args.target_dir:
        parser.error("Cannot use --download-tashkela and --target-dir together")

    if not args.download_tashkela and not args.target_dir:
        parser.error("You must use either --download-tashkela or --target-dir")

    if args.download_tashkela:
        dataset_dir = Path(get_dataset())
        output_dir = Path("datasets") / "tashkela"
        return dataset_dir, output_dir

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