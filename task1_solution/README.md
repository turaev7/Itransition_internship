# TASK #1_DATA Solution

## Overview
This project ingests data from `task1_d.json` into a MySQL relational database.

The source file is not valid JSON, so Python is used to preprocess it into valid JSON format and load it into the raw table.

The required transformation is performed entirely inside the database using SQL.

## Tech Stack
- Python
- MySQL
- XAMPP
- phpMyAdmin

## Project Structure
- `data/task1_d.json` — source data file
- `src/load_data.py` — ingestion script
- `sql/creating_tables.sql` — creates the raw table
- `sql/build_summary.sql` — creates the summary table
- `requirements.txt` — Python dependency list

## Database Tables
### `books_raw`
Stores the ingested raw records.

Fields:
- `id`
- `title`
- `author`
- `genre`
- `publisher`
- `publication_year`
- `price_text`

### `books_summary`
Stores the aggregated output with:
- `publication_year`
- `book_count`
- `average_price`

## Transformation Logic
The summary table is created in SQL inside MySQL.

Logic:
- group records by `publication_year`
- count books published that year
- keep USD prices as-is
- convert EUR prices to USD using `€1 = $1.2`
- round average price to 2 decimal places

## How to Run
1. Start Apache and MySQL in XAMPP
2. Create the database in phpMyAdmin
3. Run `sql/creating_tables.sql`
4. Run the ingestion script:
   ```bash
   python src/load_data.py