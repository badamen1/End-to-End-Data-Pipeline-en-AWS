CREATE TABLE ecommerce_db.orders_parquet
WITH (
    format = 'PARQUET',
    external_location = 's3://tu-datalake/processed/ecommerce/orders/'
) AS

SELECT *
FROM ecommerce_db.orders;