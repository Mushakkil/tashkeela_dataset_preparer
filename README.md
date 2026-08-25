# Tashkeela Dataset Preparer

> [!CAUTION]
> This repo is not fully ready for production-level usage

## Procedure

This repo do the following:

1. Downloads the dataset from Kaggle hub, then unpacks it (Dataset name is linuxscout/tashkeela)
2. Extracts relavent data for Arabic diacritization
    - FILENAME: the book name cleaned and connected using "\_"
    - NON_DIACRRITIC: non-diacritize Arabic text
    - DIACRRITIC: diacritize Arabic text
3. Creates Pandas' Dataframe for each book/document
4. Saves each Dataframe into CSV file and save it into {repo_dir}/Datasets

## Output

- ### Output is saved into {repo_dir}/Datasets
- ### There are 390 unique CSV data set named after each book it represents and index

## How to use it

```bash
git clone https://github.com/Mushakkil/tashkeela_dataset_preparer.git
cd tashkeela_dataset_preparer

# install dependecies
uv sync

# Usage
uv run python src/app.py <options>
```

## Options

- You must specify either `-D, --target-dir` or enable `--download-tashkela` to use the script

| options             | Help                                       | Default  | Required                                  |
| ------------------- | ------------------------------------------ | -------- | ----------------------------------------- |
| -D, --target-dir    | Directory containing the .txt files        | None     | if ---download-tashkela was not specified |
| --download-tashkela | download Tashkela dataset, then process it | Disabled | True if --target-dir was not specified    |
| -v, --verbose       | Diables all logs messages                  | Disabled | False                                     |
