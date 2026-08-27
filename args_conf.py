import argparse

parser = argparse.ArgumentParser(
	prog="tashkeela_dataset_preparer",
	description="download and prepare tashkeela dataset. (Could be ported for any txt file)",
)

parser.add_argument(
	"-D",
	"--target-dir",
	type=str,
	required=True,
	help="Directory containing the .txt files",
)

parser.add_argument(
	"-v",
    "--verbose",
    action="store_true",
    help="disable all logs messages form appereing in stdout"
)
