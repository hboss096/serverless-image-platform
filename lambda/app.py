import json
import boto3
import os

s3 = boto3.client('s3')

def lambda_handler(event, context):
    
    # Get bucket and file info from event
    source_bucket = event['Records'][0]['s3']['bucket']['name']
    source_key = event['Records'][0]['s3']['object']['key']
    
    print(f"File received: {source_key}")
    
    # Create new file name
    new_key = f"processed-{source_key}"
    
    destination_bucket = os.environ['DESTINATION_BUCKET']
    
    # Copy file to processed bucket
    s3.copy_object(
        Bucket=destination_bucket,
        CopySource={'Bucket': source_bucket, 'Key': source_key},
        Key=new_key
    )
    
    print(f"File copied to {destination_bucket} as {new_key}")
    
    return {
        'statusCode': 200,
        'body': json.dumps('File processed successfully!')
    }

