-- 1. Create the production analytics schema table
CREATE TABLE IF NOT EXISTS gold_zone.dim_products (
    product_id INT,
    product_name_clean VARCHAR(255),
    price NUMERIC(10,2),
    category VARCHAR(100),
    is_premium_item BOOLEAN,
    processed_at TIMESTAMP DEFAULT SYSDATE
)
DISTSTYLE KEY
DISTKEY (category)
SORTKEY (product_id);

-- 2. Execute highly optimized parallel loading via the Redshift COPY engine
COPY gold_zone.dim_products
FROM 's3://my-de-portfolio-raw-zone-unique/data/warehouse/dim_products_refined.parquet'
IAM_ROLE 'arn:aws:iam::123456789012:role/MyRedshiftRole'
FORMAT AS PARQUET;

