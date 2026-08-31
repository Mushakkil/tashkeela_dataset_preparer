from args_conf import parser
from pathlib import Path
from downloader.downloader import get_dataset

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