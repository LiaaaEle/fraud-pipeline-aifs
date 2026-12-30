import os
import json
import warnings
from pathlib import Path

import boto3
import pandas as pd
from botocore.exceptions import ClientError
from dotenv import load_dotenv

from datetime import datetime, timezone
import json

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

S3_BUCKET_NAME = os.environ.get("S3_BUCKET_NAME")
if not S3_BUCKET_NAME:
    raise RuntimeError("Missing S3_BUCKET_NAME in environment variables.")

BATCH_ID = "demo-001"
PREFIX = f"bronze/fraud/batch_id={BATCH_ID}/"
DATA_KEY = f"{PREFIX}transactions.json"
MANIFEST_KEY = f"{PREFIX}manifest.json"
LOCAL_FILE = Path("src/sample_transactions.json")

def key_exists(bucket: str, key: str) -> bool:
    try:
        client.head_object(Bucket=bucket, Key=key)
        return True
    except ClientError as exc:
        if exc.response["Error"]["Code"] == "404":
            return False
        raise

# 1. Upload transactions.json safely (upload if new, skip if identical, error if modified)
local_bytes = LOCAL_FILE.read_bytes()

if not key_exists(S3_BUCKET_NAME, DATA_KEY):
    client.upload_file(
        Filename=str(LOCAL_FILE),
        Bucket=S3_BUCKET_NAME,
        Key=DATA_KEY,
    )
    print(f"[UPLOADED] {DATA_KEY}")
else:
    remote_bytes = client.get_object(Bucket=S3_BUCKET_NAME, Key=DATA_KEY)[
        "Body"
    ].read()
    if remote_bytes == local_bytes:
        print(f"[SKIPPED] {DATA_KEY} already landed with identical content.")
    else:
        raise ValueError(
            f"[ERROR] {DATA_KEY} already exists with different content! Refusing to overwrite."
        )

# 2. Upload manifest.json safely (never overwrite an existing manifest on a second run)
if not key_exists(S3_BUCKET_NAME, MANIFEST_KEY):
    manifest = {
        "batch_id": BATCH_ID,
        "captured_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "julie_platform",
        "ingestion_method": "local_boto3_script",
        "synthetic": True,
    }
    client.put_object(
        Bucket=S3_BUCKET_NAME,
        Key=MANIFEST_KEY,
        Body=json.dumps(manifest, indent=2).encode("utf-8"),
        ContentType="application/json",
    )
    print(f"[UPLOADED] {MANIFEST_KEY}")
else:
    print(f"[SKIPPED] {MANIFEST_KEY} already landed; keeping original captured_at.")

# 3. Verify objects currently in Bronze
print("\nCurrent objects in Bronze:")
response = client.list_objects_v2(Bucket=S3_BUCKET_NAME, Prefix=PREFIX)
for obj in response.get("Contents", []):
    print(obj["Key"], "-", obj["Size"], "bytes")