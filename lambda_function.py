import boto3
from botocore.exceptions import ClientError

s3 = boto3.client('s3')

def lambda_handler(event, context):

    # Get all S3 buckets
    response = s3.list_buckets()

    print("Checking S3 bucket encryption status...\n")

    # Loop through buckets
    for bucket in response['Buckets']:

        bucket_name = bucket['Name']

        try:
            # Check bucket encryption
            s3.get_bucket_encryption(
                Bucket=bucket_name
            )

            print(f"Bucket '{bucket_name}' is encrypted.")

        except ClientError as e:

            error_code = e.response['Error']['Code']

            # If encryption is missing
            if error_code == 'ServerSideEncryptionConfigurationNotFoundError':

                print(f"Bucket '{bucket_name}' is NOT encrypted.")

            else:
                print(f"Error checking bucket '{bucket_name}': {e}")

    return {
        'statusCode': 200,
        'body': 'S3 encryption audit completed'
    }