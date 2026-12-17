# Cloud Data Pipeline

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square) ![BigQuery](https://img.shields.io/badge/BigQuery-4285F4?style=flat-square) [![CI](https://github.com/nanarii1/cloud-data-pipeline/actions/workflows/test.yml/badge.svg)](https://github.com/nanarii1/cloud-data-pipeline/actions/workflows/test.yml)

An ETL prototype for transforming raw order exports into validated, BigQuery-ready records and reproducible business metrics.

```mermaid
flowchart LR
    CSV --> Validation
    Validation --> Rejects[Quality report]
    Validation --> NDJSON
    NDJSON --> BQ[BigQuery partitioned table]
    BQ --> SQL[Monthly regional KPIs]
```

## Run locally
```bash
python pipeline.py
python -m unittest discover -s tests -v
```

The sample has eight accepted orders and three rejected rows (duplicate, invalid date, negative amount). [Sample quality report](example/quality.json) and [NDJSON](example/orders.ndjson) are included.

## Optional Google Cloud deployment

Install the official Google Cloud CLI, authenticate to **your own test project**, create a dataset called `portfolio` in a chosen location, and run the supplied [schema](sql/schema.sql) through the BigQuery console in that project. Load the validated NDJSON into the table using a **write-truncate** load job for this repeatable snapshot (do not use this against production data). Run [monthly KPIs](sql/monthly_kpis.sql) and reconcile the result against the local quality report. The JSON schema is also supplied.

Cloud deployment requires an authorized GCP project, permissions and billing configuration; it has not been executed here. Review quotas and costs before running. The local path is fully offline.

**Design:** partition by date; cluster by region; store monetary values in integer cents; discard duplicate IDs with quality reporting. All example records are synthetic. Independent learning project, initially developed with AI assistance for review and practice.

**PT-BR:** pipeline ETL com preparação para BigQuery e métricas SQL, sem depender de cloud para o teste local.
