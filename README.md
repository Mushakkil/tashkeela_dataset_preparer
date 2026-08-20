# Tashkeela Dataset Preparer

> [!CAUTION]
> This repo is not fully ready for production-level usage

## Procedure
This repo do the following:
1. Downloads the dataset from Kaggle hub, then unpacks it (Dataset name is linuxscout/tashkeela)
2. Renames some of the files
3. Extracts relavent data for Arabic diacritization
   - FILENAME: the book name cleaned and connected using "_"
   - NON_DIACRRITIC: The target, non-diacritize Arabic text
   - DIACRRITIC: The label, diacritize Arabic text
5. Creates Pandas' Dataframe for each book/document
6. Saves each Dataframe into CSV file and save it into {repo_dir}/Datasets

## Output
 - ### Output is saved into {repo_dir}/Datasets
 - ### There are 386 unique CSV data set named after each book it represents and index

## How to use
> [!NOTE]  
> TODO
