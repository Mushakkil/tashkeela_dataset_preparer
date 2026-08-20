import os
import re
from pathlib import Path

import pandas as pd

from pyarabic.araby import strip_diacritics

from utils.prepare_dataset.preprocess import preprocess
from utils.prepare_dataset.postprocess import postprocess
from utils.prepare_dataset.split_corpus import split_corpus
from downloader.downloader import get_dataset


DATASETS_DIST = "./Datasets"


def main():
    """
    Iterate through all files inside dataset_archived
    process each file, pre-process it, then post-process each sentance
    create DataFrame for each file, then save it using the {file name}.csv

    @auther HUiLAA
    @TODO: reduce the complexity problem
    """
    os.makedirs(DATASETS_DIST, exist_ok=True)

    for path in Path(get_dataset()).rglob("*"):
        if not path.is_file(): 
            continue

        with open(path, encoding="utf-8") as file:

            book_record = []
            book_name_normalized = strip_diacritics(
                re.sub(r'\W+', '_', str(path.stem))
            )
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
                    #compression={'method': 'bz2', 'compresslevel': 5}
                )
            except:
                print(f"{path.stem}.csv already exist. skipping")


if __name__ == "__main__":
    main()