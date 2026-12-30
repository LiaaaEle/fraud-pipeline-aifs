| Indicator                                      | First practiced           | Evidence to link                                                                                            |
| ---------------------------------------------- | ------------------------- | ----------------------------------------------------------------------------------------------------------- |
| 1.1 Processing mode justified by freshness     | M03 D02                   | Processing-mode decision note                                                                               |
| 1.2 Collection sized for the source volume     | M03 D02                   | Sizing estimate, count reconciliation and loss window                                                       |
| 1.3 Flow diagram                               | M03 D01, final in M08 D10 | Diagram with entry points, intermediate storage and outputs                                                 |
| 2.1 Modular transformations in layers          | M03 D01, M03 D03          | [Bronze/Silver/Gold layout](architecture.md), [upload_bronze.py](../src/upload_bronze.py), and [two-run Bronze upload log](evidence/bronze_runs.txt) |
| 2.2 Features suited to the model               | M04 D04, M08 D07          | `docs/features.md`, preprocessing fitted on training data only                                              |
| 2.3 Reprocessing after a rule change           | M08 D05 recovery          | Before/after comparison for two `transform_version` values                                                  |
| 3.1 Automatic scheduling                       | M03 D02, M08 D10          | Crontab and two runs on EC2 without manual launch, orchestration decision note                              |
| 3.2 DAG dependencies                           | M08 D05                   | DAG diagrams and a failed run with skipped downstream steps                                                 |
| 3.3 Reproducible in another environment        | M08 D08                   | Same commit and inputs locally and on EC2, runbook tested by a teammate                                     |
| 4.1 Schema checks at each step                 | M03 D03, M08 D05          | Boundary-check table and automatic tests                                                                    |
| 4.2 Isolation of corrupted records             | M03 D03                   | `rejected/` records with reasons while valid records load                                                   |
| 4.3 Retries for temporary failures             | M03 D02                   | Simulated timeout, retry limit and final status                                                             |
| 5.1 Masking of sensitive fields                | M03 D01, M03 D03          | Sensitive fields in the contract, keyed-hash code, minimized samples                                        |
| 5.2 Externalized secrets                       | M03 D01                   | `.env.example` and no secrets in Git or logs                                                                |
| 5.3 Secure transport between zones             | M03 D01, final in M08 D10 | Transport table with justifications                                                                         |
| 6.1 SLA and failure alerting                   | M08 D10                   | SLA definition and alert records for a failure and a delay                                                  |
| 6.2 Cost estimate                              | M08 D08 rehearsal         | Cost estimate, CPU/RAM reading and one optimization                                                         |
| 6.3 Usable processing logs                     | M03 D02, M08 D05          | Structured logs for a success and a failure                                                                 |
| 7.1 Data lineage                               | M03 D03                   | Lineage table and one record traced to its Bronze batch                                                     |
| 7.2 Backlog and sprints                        | M03 D01                   | Project board with one sprint per checkpoint                                                                |
| 7.3 Documentation another person can take over | M08 D08 rehearsal         | README, runbook and the teammate's feedback                                                                 |