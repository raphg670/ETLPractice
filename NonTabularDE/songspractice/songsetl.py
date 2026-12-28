import pandas as pd
import logging
import json
import os

logging.basicConfig(filename='songs.log',
                    level=logging.INFO,
                    format='%(levelname)s | %(message)s')

def extract(file_name):
    with open(file_name,'r') as file:
        return json.load(file)

def transform(dataframe):
    data=[]
    for title, info in dataframe.items():
        data.append({'title': title,
                    'artist': info.get('artist', 'Unknown'),
                    'streams': info.get('stats', {}).get('streams', 0)})
    table=pd.DataFrame(data)
    return table.loc[table["streams"]>1000000, :]

def load(dataframe, file_name):
    return dataframe.to_csv(file_name, index=False)
    
#extract
try:
    extracted_file=extract('songs.json')
    logging.info(f'{len(extracted_file)} rows was extracted')
except FileNotFoundError as fe:
    logging.critical(f'{fe}: File could not be found')
    raise

#transform
try:
    transformed_file= transform(extracted_file)
    logging.info(f'{len(transformed_file)}: rows has been transformed')
except KeyError as ke:
    logging.error(f'{ke}: Key was not identified')
    raise

#load
try:
    load(transformed_file, 'popular_songs.csv')
    logging.info(f'{len(transformed_file)} rows has been saved to popular_songs.csv')
except PermissionError as pe:
    logging.error(f'{pe}: error saving popular_songs.csv')
    raise

print(os.path.exists('popular_songs.csv'))