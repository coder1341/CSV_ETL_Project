# CSV ETL Project

## Overview
This project demonstrates a simple ETL (Extract, Transform, Load) pipeline using Python.

## Project Structure

```
CSV_ETL_Project/
│
├── data/
│   └── students.csv
├── extract.py
├── transform.py
├── load.py
├── main.py
├── .env
├── requirements.txt
├── README.md
└── students.db
```

## Technologies Used

- Python
- Pandas
- SQLite
- Python-dotenv

## How It Works

1. Extracts data from a CSV file.
2. Transforms the data by formatting it.
3. Loads the data into a SQLite database.

## Run the Project

```bash
python main.py
```

## Output

```
Data loaded successfully.
ETL Pipeline Completed Successfully!
```