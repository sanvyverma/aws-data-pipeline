CREATE EXTERNAL TABLE netflix_processed (
    show_id STRING,
    type STRING,
    title STRING,
    director STRING,
    cast_members STRING,
    country STRING,
    date_added STRING,
    release_year STRING,
    rating STRING,
    duration STRING,
    listed_in STRING,
    description STRING,
    content_category STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
   "separatorChar" = ",",
   "quoteChar" = "\"",
   "escapeChar" = "\\"
)
LOCATION 's3://sanvy-data-lake-2026/processed/'
TBLPROPERTIES ("skip.header.line.count"="1");