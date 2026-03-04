SELECT content_category, COUNT(*) 
FROM netflix_processed
GROUP BY content_category;


SELECT country, COUNT(*) AS total
FROM netflix_processed
WHERE country IS NOT NULL
GROUP BY country
ORDER BY total DESC
LIMIT 10;