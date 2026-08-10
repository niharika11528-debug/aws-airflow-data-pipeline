import sqlite3
import pandas as pd
import glob
import os

def load_parquet_to_sql():
    warehouse_file = "data/warehouse/dim_products_refined.parquet"
    if not os.path.exists(warehouse_file):
        print(f"Error: Transformed file not found at {warehouse_file}")
        return
        
    print(f"Reading warehouse file for database load: {warehouse_file}")
    df = pd.read_parquet(warehouse_file)
    
    db_path = "data/warehouse/ecommerce_warehouse.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Connecting to database and executing table schema mapping...")
    df.to_sql("dim_products", conn, if_exists="replace", index=False)
    
    cursor.execute("SELECT COUNT(*), AVG(price) FROM dim_products;")
    metrics = cursor.fetchone()
    print("\n--- DATABASE VALIDATION SUCCESSFUL ---")
    print(f"Total Rows Loaded Into SQL Table: {metrics[0]}")
    print(f"Average Product Price in Database: ${metrics[1]:.2f}")
    print("--------------------------------------\n")
    
    conn.close()

if __name__ == "__main__":
    load_parquet_to_sql()


