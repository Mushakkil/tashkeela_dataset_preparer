import stat
import tarfile

from pathlib import Path

import kagglehub

DATASET_NAME = "linuxscout/tashkeela"
ARCHIVE_DIST = Path(kagglehub.dataset_download(DATASET_NAME, ))
OUTPUT_DIR = Path("datasets_archive")
DATASET_DIST = OUTPUT_DIR / "Tashkeela-arabic-diacritized-text-utf8-0.3"

def get_dataset():
    """
    Download the dataset from Kaggle, then unpack it into OUTPUT_DIR (dataset_archived)
    """
    if not extracted_dataset_exists():
        OUTPUT_DIR.mkdir(exist_ok=True)

        archives = list(ARCHIVE_DIST.glob("*.tar.bz2"))

        if not archives:
            raise FileNotFoundError(f"No .tar.bz2 archive found in {ARCHIVE_DIST}")

        try:
            with tarfile.open(archives[0], "r:bz2") as tar:
                tar.extractall(OUTPUT_DIR, filter=text_and_safe_mode_filter)
        except FileNotFoundError as fe: 
            print("No archive files found", fe)
        except tarfile.TarError as te:
            print("Error occured while extraction of the dataset archive", te)

    else:
        print(f"Extracted archives already exists at {DATASET_DIST}. Skipping")

    return DATASET_DIST



def text_and_safe_mode_filter(member, path):
    """
    ensure safe extraction, and exclude any unwated files 
    # from https://runebook.dev/en/docs/python/library/tarfile/tarfile.tar_filter
    # with small modification
    """
    if member.isdir():
        return member 
    
    # exclude any file that is not in text.txt sub-dir
    if "texts.txt" in Path(member.name).parts[:-1]:
        print(f"extracting {member.name.lower()}")
        
        # --- Modification for Security ---
        # The built-in 'data' filter does this, but here's how to do it manually:
        # Clear high mode bits (setuid, setgid, sticky) and group/other write bits
        member.mode &= ~stat.S_ISUID  # Clear setuid
        member.mode &= ~stat.S_ISGID  # Clear setgid
        member.mode &= ~stat.S_ISVTX  # Clear sticky bit
        
        # allow user/group/other to read only
        member.mode &= 0o444
        
        return member
    else:
        print(f"Filtering out: {member.name} (not needed)")
        return None


def extracted_dataset_exists() -> bool:
    """
    prevent re-extract existing dataset
    # might be source of future bug. file do exist, but empty. 
    """
    return len(list(DATASET_DIST.rglob("*"))) >= 300
