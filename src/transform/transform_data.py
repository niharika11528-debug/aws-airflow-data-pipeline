import pandas as pd
import glob
import os

def clean_and_transform():
    local_files = glob.glob("/tmp/products_*.parquet")
    if not local_files:
        print("No raw ingestion datasets located for transformations.")
        return
        
    latest_file = max(local_files, key=os.path.getctime)
    print(f"Transforming recent extraction module source: {latest_file}")
    
    df = pd.read_parquet(latest_file)
    
    df['product_name_clean'] = df['title'].str.upper()
    df['is_premium_item'] = df['price'] > 50
    
    transformed_df = df[['id', 'product_name_clean', 'price', 'category', 'is_premium_item']]
    
    os.makedirs("data/warehouse", exist_ok=True)
    warehouse_target = "data/warehouse/dim_products_refined.parquet"
    transformed_df.to_parquet(warehouse_target, index=False)
    print(f"Data layer transformed and loaded successfully to: {warehouse_target}")

if __name__ == "__main__":
    clean_and_transform()

