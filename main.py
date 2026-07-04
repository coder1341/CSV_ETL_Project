import os
from dotenv import load_dotenv

from extract import extract_data
from transform import transform_data
from load import load_data

load_dotenv()

csv_file = os.getenv("CSV_FILE")

data = extract_data(csv_file)

transformed_data = transform_data(data)

load_data(transformed_data)

print("ETL Pipeline Completed Successfully!")