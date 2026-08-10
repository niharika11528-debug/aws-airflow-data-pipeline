import boto3
import os

def create_pipeline_bucket():
    s3_client = boto3.client('s3', region_name='us-east-1')
    bucket_name = 'my-de-portfolio-raw-zone-unique'
    try:
        s3_client.create_bucket(Bucket=bucket_name)
        print(f"Bucket '{bucket_name}' created successfully.")
    except Exception as e:
        print(f"Error or bucket exists: {e}")

if __name__ == "__main__":
    create_pipeline_bucket()

