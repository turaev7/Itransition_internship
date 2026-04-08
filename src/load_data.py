import json
import re
import mysql.connector
from pathlib import Path

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "data1_db"
}

FILE_PATH = Path("data/task1_d.json")


def convert_invalid_json_to_valid_json(text: str) -> str:
    text = re.sub(r':(\w+)=>', r'"\1":', text)
    return text


def main():
    raw_text = FILE_PATH.read_text(encoding="utf-8")
    valid_json_text = convert_invalid_json_to_valid_json(raw_text)

    try:
        records = json.loads(valid_json_text)
    except json.JSONDecodeError as e:
        print("JSON parsing failed:")
        print(e)
        return

    print(f"Parsed records: {len(records)}")

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    insert_sql = """
        INSERT INTO books_raw
        (id, title, author, genre, publisher, publication_year, price_text)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    rows = []
    for r in records:
        rows.append((
            str(r["id"]),
            r["title"],
            r["author"],
            r["genre"],
            r["publisher"],
            int(r["year"]),
            r["price"]
        ))

    cursor.executemany(insert_sql, rows)
    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM books_raw")
    count = cursor.fetchone()[0]
    print(f"Rows in books_raw: {count}")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    main()