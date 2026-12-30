# Fraud pipeline

Fraud pipeline (AIFS training project)

## **Cleanup**

Follow these steps to remove temporary test objects and local artifacts after running a demo or checkpoint rehearsal without affecting your Git repository.

**1. Remove Demo Objects from S3 Bronze**

Delete only the test batch prefix (`batch_id=demo-001`) so other prefixes in the bucket remain intact:

```bash
aws s3 rm "s3://${S3_BUCKET_NAME}/bronze/fraud/batch_id=demo-001/" --recursive
```

Verify that the prefix is empty:

```bash
aws s3 ls "s3://${S3_BUCKET_NAME}/bronze/fraud/batch_id=demo-001/"
```

*(If you created a dedicated sandbox bucket for M03 D01 and no longer need it, empty all zones first and delete the bucket with* `aws s3 rb "s3://${S3_BUCKET_NAME}" --force`*.)*

**2. Clean Local Temporary Files & Caches**

Remove local Python caches or temporary downloaded fixtures (do **not** delete tracked files under the `docs` folder):

```bash
rm -rf __pycache__ src/__pycache__ .pytest_cache
```

**3. Protect Credentials Before Pushing**

Before committing or sharing your workspace:

- Confirm `.env` is listed in `.gitignore` and is **untracked** (`git status`).
- Ensure only placeholder variable names exist in `.env.example`.
- Rotate or deactivate temporary IAM access keys in the AWS IAM console once the project evaluation is complete.