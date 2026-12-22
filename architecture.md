## Diagram

## Transport Table

| Link                        | Protocol | Protection                                          | Why it is enough |
| --------------------------- | -------- | --------------------------------------------------- | ---------------- |
| Upload script → S3          | HTTPS    | S3 encrypts when uploading and downloading objects. |                  |
| Objects stored in S3 bucket | SSE-S3   | S3 encrypts objects at rest.                        |                  |