import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from args_conf import parser

import pandas as pd

from pyarabic.araby import strip_diacritics

from utils.prepare_dataset.preprocess import preprocess
from utils.prepare_dataset.postprocess import postprocess
from utils.prepare_dataset.split_corpus import split_corpus
from downloader.downloader import get_dataset


DATASETS_DIST = str("")
DATASET_ARCHIVE_PATH = str("")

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

            book_record = []
            book_name_normalized = strip_diacritics(re.sub(r'\W+', '_', str(path.stem)))
            book_database_dist = Path(f"{DATASETS_DIST}/{book_name_normalized}.csv")

            if book_database_dist.exists(): 
                print(f"{path.stem.lower()}.csv already exist. skipping")
                continue
            
            print(f"processing {path.name.lower()}")
            for raw_line in file:
                line = preprocess(raw_line)

                if not line:
                    continue

                sentences = split_corpus(line)
                for sentence in sentences:
                    sentence = postprocess(sentence)

                    if not sentence:
                        continue
                    
                    book_record.append({
                        "FILENAME": f"{book_name_normalized}",
                        "DIACRRITIC": sentence,
                        "NON_DIACRRITIC": strip_diacritics(sentence)
                    })
            
            try:
                pd.DataFrame(book_record).to_csv(
                    book_database_dist,
                    mode="x",
                    # compression={'method': 'bz2', 'compresslevel': 5}
                )
            except:
                print(f"{path.stem}.csv already exist. skipping")


if __name__ == "__main__":
    args = parser.parse_args()

    if args.verbose:
        class NullDevice:
            def write(self, s):
                pass
        # Redirect stdout to NullDevice
        sys.stdout = NullDevice()

    if args.download_tashkela and args.target_dir:
        raise parser.error("Cannot use --download-tashkela and --target-dir together")

    if not args.download_tashkela and not args.target_dir:
         raise parser.error("You must use either --download-tashkela or --target-dir together")

    if args.download_tashkela:
        DATASET_ARCHIVE_PATH = get_dataset()
        DATASETS_DIST =  os.path.join("datasets", "tashkela")

    if args.target_dir:
        p = Path(args.target_dir)
        if p.exists():
            DATASET_ARCHIVE_PATH = p.resolve()
            # ! ???
            DATASETS_DIST = os.path.join("datasets", "shamela")
        else:
            raise parser.error("Target dir does not exist")

    sys.exit(main())