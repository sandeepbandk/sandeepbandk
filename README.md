# Hi, I'm Sandeep

**Data Engineering · Cloud Architecture · Technical Leadership**

I build data platforms for banking and healthcare. I focus on a question that matters when a pipeline fails halfway through a run — can the team recover safely and prove the numbers are right?

## How I approach data engineering

- **Make onboarding repeatable.** I use YAML to define source mappings, validation rules and load strategies so teams can add datasets without copying entire pipelines.
- **Design for recovery.** I use checkpoints, idempotent writes and reconciliation checks to replay failed batches without duplicating records.
- **Make data traceable.** I connect source records to reporting tables through audit logs and lineage so analysts can investigate discrepancies.
- **Help teams own what they build.** I work with engineers on design reviews, performance tuning and production support.

## Tools I work with

| Area | Technologies |
| --- | --- |
| Languages and processing | Python, SQL, PySpark, Spark |
| AWS | S3, Glue, EMR, Step Functions, Redshift |
| Google Cloud | BigQuery, Dataflow, Pub/Sub, Composer |
| Lakehouse and warehousing | Databricks, Delta Lake, Unity Catalog, Snowflake |
| Streaming and orchestration | Kafka, Kinesis, Airflow |

## A design problem I enjoy

A payment arrives after the daily collections report has closed. How should the next run update the account balance while preserving the figures that yesterday’s report showed?

I start by separating when the payment took effect from when the platform received it. That lets the team reconstruct what was known at reporting time and explain later corrections.