import os
import json
import warnings
from pathlib import Path

import boto3
import pandas as pd
from botocore.exceptions import ClientError
from dotenv import load_dotenv

warnings.filterwarnings("ignore")

for _dir in (Path.cwd(), *Path.cwd().parents):
    _env_path = _dir / ".env"
    if _env_path.is_file():
        load_dotenv(_env_path, override=True)
        break
else:
    load_dotenv()

if not os.environ.get("AWS_ACCESS_KEY_ID") or not os.environ.get("AWS_SECRET_ACCESS_KEY"):
    raise RuntimeError(
        "Missing AWS_ACCESS_KEY_ID or AWS_SECRET_ACCESS_KEY. "
        "Add a .env file at the repo root, or export both variables in your shell, then re-run this cell."
    )

# Credentials must come from the environment, not from hardcoded strings.
session = boto3.Session(
    aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
)

client = session.client("s3")

response = client.list_buckets()
[b["Name"] for b in response["Buckets"]]

S3_BUCKET_NAME = os.environ.get("S3_BUCKET_NAME")

client.upload_file(
    Filename="src/sample_transactions.json",
    Bucket=S3_BUCKET_NAME,
    Key="bronze/fraud/batch_id=demo-001/transactions.json",
)

response = client.list_objects_v2(Bucket=S3_BUCKET_NAME, Prefix="bronze/fraud/batch_id=demo-001/")
for obj in response.get("Contents", []):
    print(obj["Key"], "-", obj["Size"], "bytes")
