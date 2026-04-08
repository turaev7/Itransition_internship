DROP TABLE IF EXISTS books_summary;

CREATE TABLE books_summary AS
SELECT
    publication_year,
    COUNT(*) AS book_count,
    ROUND(
        AVG(
            CASE
                WHEN price_text LIKE '$%' THEN CAST(REPLACE(price_text, '$', '') AS DECIMAL(10,2))
                WHEN price_text LIKE '€%' THEN ROUND(CAST(REPLACE(price_text, '€', '') AS DECIMAL(10,2)) * 1.2, 2)
                ELSE NULL
            END
        ),
        2
    ) AS average_price
FROM books_raw
GROUP BY publication_year
ORDER BY publication_year;