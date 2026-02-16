import boto3
import os


class StorageClient:
    def __init__(self):
        provider = os.getenv("STORAGE_PROVIDER")

        if provider == "minio":
            self.client = boto3.client(
                "s3",
                endpoint_url=os.getenv("MINIO_ENDPOINT"),
                aws_access_key_id=os.getenv("MINIO_ACCESS_KEY"),
                aws_secret_access_key=os.getenv("MINIO_SECRET_KEY"),
                region_name="us-east-1"
            )
        else:
            raise ValueError("Unsupported storage provider")

        self.bucket = os.getenv("BUCKET_NAME")

    def fetch_file(self, key: str) -> bytes:
        response = self.client.get_object(
            Bucket=self.bucket,
            Key=key
        )
        return response["Body"].read()

