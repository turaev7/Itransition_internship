DROP TABLE IF EXISTS books_summary;
DROP TABLE IF EXISTS books_raw;

CREATE TABLE books_raw (
    id VARCHAR(30) PRIMARY KEY,
    title TEXT,
    author TEXT,
    genre TEXT,
    publisher TEXT,
    publication_year INT,
    price_text VARCHAR(20)
);