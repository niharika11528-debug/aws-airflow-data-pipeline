from datetime import datetime, timedelta
import os
import requests
import pandas as pd
import boto3
from airflow import DAG
from airflow.operators.python import PythonOperator

# Import our custom transform and load modules matching your file capitalization
from src.transform.transform_data import clean_and_transform
from src.transform.Load_to_db import load_parquet_to_sql

BUCKET_NAME = 'my-de-portfolio-raw-zone-unique'
AWS_REGION = 'us-east-1'

def extract_api_to_s3(**context):
    url = "https://fakestoreapi.com"
    response = requests.get(url)
    response.raise_for_status()
    df = pd.DataFrame(response.json())
    
    execution_date = context['ds']
    file_key = f"raw/products/year={execution_date[:4]}/month={execution_date[5:7]}/products_{execution_date}.parquet"
    local_path = f"/tmp/products_{execution_date}.parquet"
    
    df.to_parquet(local_path, index=False)
    s3_client = boto3.client('s3', region_name=AWS_REGION)
    s3_client.upload_file(local_path, BUCKET_NAME, file_key)

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2026, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG('ecommerce_aws_pipeline', default_args=default_args, schedule_interval='@daily', catchup=False) as dag:
    
    ingest_task = PythonOperator(
        task_id='extract_api_to_s3', 
        python_callable=extract_api_to_s3
    )
    
    transform_task = PythonOperator(
        task_id='transform_staging_data',
        python_callable=clean_and_transform
    )

    load_db_task = PythonOperator(
        task_id='load_to_relational_db',
        python_callable=load_parquet_to_sql
    )

    # 3-task dependency mapping chain (Extract >> Transform >> Load)
    ingest_task >> transform_task >> load_db_task

