import pandas as pd
import json
import os
import logging

logging.basicConfig(
    filename='employees.log',
    level= logging.INFO,
    format= '%(levelname)s | %(message)s'
    )

def extract(file_name):
    with open(file_name, 'r') as file:
        return json.load(file)

try:
    raw_employees= extract("employees.json")
    logging.info(f'{len(raw_employees)} rows has been extracted')
except FileNotFoundError as fe:
    logging.critical(f'{fe}: The file could not be extracted because it does not exist')
    raise

def transform(dataframe):
    rows=[]
    for i in dataframe:
        rows.append({'name': i, 'department': dataframe[i]['department'], 'salary': dataframe[i]['info']['salary'], 'years': dataframe[i]['info']['years']})
    table= pd.DataFrame(rows)
    return table.loc[table['years']>=3, ['name', 'department', 'salary']]

try:
    clean_employees= transform(raw_employees)
    logging.info(f'{len(clean_employees)} rows has been kept since they are 3 years or greater')
except KeyError as ke:
    logging.error(f'{ke}: This Key could not be found')
    raise

def load(dataframe, file_name):
    dataframe.to_csv(file_name, index=False)

try:
    load(clean_employees, 'senior_employees.csv')
    logging.info(f'{len(clean_employees)} rows has been loaded to senior_employees.csv')
except PermissionError as pe:
    logging.error(f'{pe}: could not save the file, it might be open somewhere')
    raise

print(os.path.exists('./senior_employees.csv'))

rows=[]
for i in players:
    rows.append({'name': i, 'team': players[i]['team'], 'goals': players[i]['stats']['goals']})
table=pd.DataFrame(rows)
print(table)
