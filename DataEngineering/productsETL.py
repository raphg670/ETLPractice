import pandas as pd
import os
import logging

logging.basicConfig(
    filename='trackingproducts.log',
    filemode="w",
    level= logging.INFO,
    format='%(levelname)s | %(message)s'
    )

def extract(file_name):
    return pd.read_csv(file_name)

try:
    extracted_file= extract("raw_products.csv")
    logging.info(f'{len(extracted_file)} rows has been extracted')
except FileNotFoundError as fe:
    logging.critical(f'{fe}: raw_products.csv not found')
    raise

def transform(dataframe):
    return dataframe.loc[dataframe["stock"]>0, ["product", "price", "stock"]]

try:
    clean_products= transform(extracted_file)
    logging.info(f'{len(clean_products)} rows have stocks greater than 0')
except KeyError as ke:
    logging.error(f'{ke}: key not found')
    raise

def load(dataframe, file_name):
    return dataframe.to_csv(file_name, index=False)

try:
    load(clean_products, "in_stock.csv")
    logging.info(f'{len(clean_products)} rows got saved into in_stock.csv')
except PermissionError as pe:
    logging.error(f'{pe}: You do not have permission to save')
    raise

print(os.path.exists("./in_stock.csv"))




