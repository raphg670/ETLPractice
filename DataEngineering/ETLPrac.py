"""import pandas as pd

file_name= "students.csv"

def extract(file_name):
    return pd.read_csv(file_name)

extracted_file= extract(file_name)

def transform(data_frame):
    return data_frame.loc[data_frame["score"]>=80, ["name", "score"]]

transformed_data=transform[extracted_file]

def load(data_frame, file_name):
    data_frame.to_csv(file_name)

load(transformed_data, "honor_roll.csv")


import pandas as pd

def extract(file_name):
    return pd.read_parquet(file_name)

raw_orders= extract("orders.parquet")

def transform(dataframe):
    dataframe["Order Date"]= pd.to_datetime(dataframe["Order Date"], format= "%m/%d/%y %H:%M")
    return dataframe.loc[dataframe["Price Each"]>50, ["Order ID", "Price Each"]]

clean_orders=transform(raw_orders)

clean_orders.nlargest(3, "Price Each")

def load(dataframe, file_name):
    return dataframe.to_csv(file_name)

load(clean_orders, "clean_orders.csv")

import pandas as pd
def extract(file_name):
    return pd.read_csv(file_name)

extracted_file= extract("sales.csv")

def transform(dataframe):
    return dataframe.loc[dataframe["Quantity"]>2, :]

transformed_data=transform(extracted_file)

def load(dataframe, filename):
    dataframe.to_csv(filename)

print(load(transformed_data, "big_orders.csv"))

import os
file_exists= os.path.exists("big_orders.csv")
"""
import logging
logging.basicConfig(format='%(levelname)s | %(message)s', level=logging.DEBUG)
logging.info("Data loaded")
logging.warning("Missing Prices")


