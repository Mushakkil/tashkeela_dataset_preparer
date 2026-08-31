import argparse

parser = argparse.ArgumentParser(
	prog="tashkeela_dataset_preparer",
	description="download and prepare tashkeela dataset. (Could be ported for any txt file)",
)

parser.add_argument(
	"-D",
	"--target-dir",
	type=str,
	help="Directory containing the .txt files",
)

parser.add_argument(
	"--download-tashkela",
	action="store_true",
	required=False,
	help="use it if you want to build your dataset from tashkela ",
)

parser.add_argument(
	"-v",
    "--verbose",
    action="store_false",
    help="disable all logs messages form appereing in stdout"
)
