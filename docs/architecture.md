## ETL Architecture Diagram

```markdown
![ETL Architecture Diagram: From Source to Gold](../src/ETL_architecture_diagram.png)
```

## Transport Table

| Link                        | Protocol | Protection                                                              | Why it is enough                                                                                                   |
| --------------------------- | -------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Upload script → S3 | HTTPS | Encrypts data in transit and protects the connection from tampering. | The script sends the file over an encrypted connection; this ensures that its contents and credentials are protected during transit against unauthorized access or modification over the network. |
| Objects stored in S3 bucket | SSE-S3 | S3-managed encryption at rest. | S3 encrypts the object data while stored and decrypts it when an authorized request retrieves it. |