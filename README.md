# PUBG Match Stats ETL Pipeline

## Project Overview
An end-to-end Data Engineering (ETL) pipeline that extracts real match data from the official **PUBG Developer API**, transforms the complex nested JSON response into a structured tabular format, and loads the data into both CSV and a Relational Database (SQLite) for further analysis and dashboarding.

## Tech Stack
* **Language:** Python
* **Data Extraction (API):** `requests` library to fetch data from PUBG REST API.
* **Data Transformation:** `pandas` for flattening nested JSON and data cleaning.
* **Data Loading:** `sqlite3` for database storage and `.to_csv` for flat files.

## How It Works
1. **Extract:** Connects to the PUBG API using Bearer Token Authentication to retrieve the latest match ID and detailed telemetry data.
2. **Transform:** Parses the heavily nested JSON payload, extracting player stats (Kills, Damage, Headshots, Time Survived) and structures it into a clean Pandas DataFrame.
3. **Load:** Saves the cleaned data into `pubg_match_stats.csv` and loads it into a local `gaming_stats.db` SQLite database (in the `match_results` table) ready for SQL querying.

## Author
**Thapakorn Phothikhaw** 
Computer Engineering Student