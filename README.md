<img src="assets/profile.svg" width="100%" alt="Sandeep Bandakinddi — Data Engineering, Cloud Architecture, AI and Agentic AI in Financial Services and Healthcare">

<p align="center">
<a href="https://www.linkedin.com/in/sandeepba/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge"></a>
<a href="https://sandeepbandk.github.io/sandeepbandk/"><img alt="Website" src="https://img.shields.io/badge/Website-12675D?style=for-the-badge"></a>
<a href="https://scholar.google.com/scholar?q=%22Sandeep+Bandakinddi%22"><img alt="Google Scholar search" src="https://img.shields.io/badge/Google_Scholar_search-3758A4?style=for-the-badge"></a>
<a href="#proposed-talks"><img alt="Proposed talks" src="https://img.shields.io/badge/Proposed_talks-684397?style=for-the-badge"></a>
<a href="https://github.com/sandeepbandk?tab=repositories"><img alt="Repositories" src="https://img.shields.io/badge/Repositories-19334A?style=for-the-badge"></a>
</p>

<p align="center">
  <a href="#open-source"><b>Open source</b></a> · <a href="https://sandeepbandk.github.io/sandeepbandk/experience.html"><b>Experience</b></a> · <a href="https://sandeepbandk.github.io/sandeepbandk/collections.html"><b>Collections</b></a> · <a href="#architecture"><b>Architecture</b></a>　 ·　 <a href="#case-study"><b>Case study</b></a>　 ·　 <a href="#toolkit"><b>Toolkit</b></a>　 ·　 <a href="https://github.com/sandeepbandk?tab=repositories"><b>Repositories ↗</b></a>
</p>

I’m a Principal Data Engineer at Capital One with 14 years in banking and healthcare. My work spans payments, acquisition integration, collections, credit risk and data governance. My independent AI and agentic AI studies explore how models use evidence and how to limit the actions an agent can take.

## Open source

### Featured project · [VerdictDelta](https://github.com/sandeepbandk/verdictdelta)

<a href="https://sandeepbandk.github.io/sandeepbandk/verdictdelta.html"><img src="assets/verdictdelta.svg" width="100%" alt="VerdictDelta approval experiment. Three configurations hold the draft. Only the combined change sends it. Open the interactive dashboard."></a>

[![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-12675D?style=flat-square)](https://github.com/sandeepbandk/verdictdelta/blob/main/LICENSE) [![PyPI release](https://img.shields.io/pypi/v/verdictdelta?style=flat-square)](https://pypi.org/project/verdictdelta/) [![Monthly downloads](https://img.shields.io/pypi/dm/verdictdelta?style=flat-square)](https://pypi.org/project/verdictdelta/) [![Dashboard](https://img.shields.io/badge/Explore-dashboard-12675D?style=flat-square)](https://sandeepbandk.github.io/sandeepbandk/verdictdelta.html)

**Would you ship a new model and a new approval policy together?** In my LangGraph example, each change passes on its own. Together they send a draft before review. VerdictDelta checks both the decision and the actions recorded by the test environment, including duplicate writes.

[Explore the dashboard](https://sandeepbandk.github.io/sandeepbandk/verdictdelta.html) · [Installation and examples](https://sandeepbandk.github.io/sandeepbandk/#verdictdelta) · [Source](https://github.com/sandeepbandk/verdictdelta) · [Report an issue](https://github.com/sandeepbandk/verdictdelta/issues/new)

Try the Apache-licensed 0.1.0a4 source with Python 3.10+. The first command after installation deliberately returns `BLOCK` (exit 1). The corrected run returns `PASS`.

```sh
python -m pip install "https://github.com/sandeepbandk/verdictdelta/archive/5a893257fcd9a5fc4c10a989d53249f8331198e7.zip"
verdictdelta demo
verdictdelta demo --corrected
```

The core demo needs no API key. Optional integrations support [LangGraph](https://github.com/sandeepbandk/verdictdelta#langgraph-lab-and-interactive-dashboard), [Ollama and OpenAI Agents SDK](https://github.com/sandeepbandk/verdictdelta#openai-agents-sdk-and-ollama). [Apache 2.0 license](https://github.com/sandeepbandk/verdictdelta/blob/main/LICENSE) · [Contribute](https://github.com/sandeepbandk/verdictdelta/blob/main/CONTRIBUTING.md)

### [PatchQuadrant](https://github.com/sandeepbandk/patchquadrant) · AI-assisted code review

[![PyPI version](https://img.shields.io/pypi/v/patchquadrant.svg)](https://pypi.org/project/patchquadrant/) [![Tests](https://github.com/sandeepbandk/patchquadrant/actions/workflows/tests.yml/badge.svg)](https://github.com/sandeepbandk/patchquadrant/actions/workflows/tests.yml)

An AI agent fixed empty input and accidentally changed zero to 10. The edited tests passed. **PatchQuadrant** compares four JUnit reports to show what the original suite caught and whether the new test reproduced the bug.

```sh
python -m pip install patchquadrant==0.1.0a1
patchquadrant --demo
```

The demo intentionally returns `BLOCK`. [Try both patches in the browser](https://sandeepbandk.github.io/sandeepbandk/#patchquadrant) · [Browse the code](https://github.com/sandeepbandk/patchquadrant) · [Find a first issue](https://github.com/sandeepbandk/patchquadrant/labels/good%20first%20issue)

<table><tr><td width="50%" valign="top">

**[AsOfAudit](https://github.com/sandeepbandk/asofaudit) · ML data quality**

Catch features that arrived after a prediction. The example flags four of five decisions.

[Try the timeline](https://sandeepbandk.github.io/sandeepbandk/#clockDemo) · [Download ZIP](https://sandeepbandk.github.io/sandeepbandk/downloads/asofaudit.zip)

</td><td width="50%" valign="top">

**[PlanCheck](https://github.com/sandeepbandk/plancheck) · Collections migration**

Find changes in payment dates, contact holds and agency ownership even when installment totals match.

[Try the CLI](https://github.com/sandeepbandk/plancheck#try-the-counterexample) · [Download ZIP](https://sandeepbandk.github.io/sandeepbandk/downloads/plancheck.zip)

</td></tr></table>

[Terminal quickstart](https://sandeepbandk.github.io/sandeepbandk/#terminal) · [All repositories](https://github.com/sandeepbandk?tab=repositories)

## Healthcare AI and machine learning

- [Readmission risk and delayed claims](https://sandeepbandk.github.io/sandeepbandk/healthcare.html#claims) · Run the synthetic feature audit and identify information that arrived after discharge.
- [Model accuracy versus review capacity](https://sandeepbandk.github.io/sandeepbandk/healthcare.html#capacity) · Change the threshold and compare recall with the number of cases a team can review.
- [Clinical summaries and amended notes](https://sandeepbandk.github.io/sandeepbandk/healthcare.html#notes) · Test version selection, access boundaries and unsupported statements.

## Architecture

**Financial close and credit risk · Reference design**

A report can balance even when individual payments are wrong. This design checks payment IDs and amounts against ledger and settlement records before releasing a new snapshot.

<img src="assets/pipeline.svg" width="100%" alt="Financial platform with three input streams, governed release, quarantine and controlled replay">

<details>
<summary><b>How I onboard a new dataset</b></summary>

I keep source mappings, load strategies and validation rules in YAML. A shared pipeline reads the configuration, checks the schema and records which version ran. Engineers can review a new source as a small configuration change.

</details>

<details>
<summary><b>How I recover a failed batch</b></summary>

I track each batch with a run ID and save progress after a successful write. If the write succeeds but the checkpoint fails, a retry uses stable record keys to avoid double counting. I reconcile counts and amounts before releasing the data.

</details>

<details>
<summary><b>How I help teams own their pipelines</b></summary>

In design reviews, I ask engineers to walk through a failure. Which alert fires? How do we trace an incorrect total to its source? Who can safely rerun the job? The answers become the recovery guide.

</details>

## Case study

### [Detecting misapplied payments when every dollar reconciles](studies/allocation-audit.md)

Two payments land on the wrong accounts. Every payment ID and amount matches, the portfolio still totals **$1,930**, and the review queue still contains one account. Both customer decisions are wrong.

The study compares allocation counts in SQL, traces the decisions affected by a correction and proposes a versioned release protocol for Databricks or Snowflake with dbt.

[Read the technical study](studies/allocation-audit.md) · [Run the Python and SQL example](studies/allocation_audit.py) · [Try the scenario](https://sandeepbandk.github.io/sandeepbandk/#allocation)

### [When the ledger changes after the decision](https://sandeepbandk.github.io/sandeepbandk/collections.html)

**Collections · Streaming systems · Model risk · AI governance**

A $250 payment reduces a $400 past-due balance to $150. It takes six minutes to reach the platform. In that interval, a midnight batch queues an email. A later reversal can restore the original balance while a newly recorded dispute still blocks outreach.

**Research question.** Can a platform invalidate only affected decisions and match the results of a full portfolio replay? An account-only check misses a restriction recorded against the same person on a different account.

The proposed design separates historical reporting from dispatch authority. It tracks effective and recorded time, follows dependencies through Neo4j and rechecks policy versions before handoff. A read-only LLM agent can summarize evidence for a reviewer. It cannot release an action.

[Read the study and references](https://sandeepbandk.github.io/sandeepbandk/collections.html) · [Explore the architecture](https://sandeepbandk.github.io/sandeepbandk/collections.html#design) · [Test eight event sequences](https://sandeepbandk.github.io/sandeepbandk/collections.html#experiment)

## Payments, acquisitions, risk and governance

[Explore the interactive bank acquisition case study](https://sandeepbandk.github.io/sandeepbandk/#banking)

<details>
<summary><b>What happens when two banks use the same account ID?</b></summary>

During an acquisition, a payment can land on the wrong account even though the combined ledger balances. Keep the originating bank and account ID together, validate the mapping at the payment’s effective time and reconcile each account before releasing risk reports. An AI agent can explain a mismatch using authorized evidence. Changing the account mapping requires separate approval.

</details>

<details>
<summary><b>Can a balanced report still be wrong?</b></summary>

Yes. Replace 24 missing $100 payments with 24 duplicate $100 payments. The row count and total both pass. Compare the frequency of each payment ID, then verify amount and currency against the ledger at the same cutoff.

</details>

<details>
<summary><b>Did the credit model learn from the future?</b></summary>

Rebuild the training set using only records available when the decision was made. Inject a backdated correction and check that the original score stays unchanged.

</details>

<details>
<summary><b>Does revoking table access protect downstream copies?</b></summary>

Test the revoked identity against dashboards, extracts and cached AI answers. Track unverified exports separately so the team can see where access remains uncertain.

</details>

[Explore more engineering case studies](https://sandeepbandk.github.io/sandeepbandk/#cases)

## Proposed talks

- **When zero variance hides missing money** · A live reconciliation failure and controlled replay.
- **What did the model know on Tuesday?** · Reconstructing credit decisions without future information.

## Toolkit

| Area | Technologies and design patterns |
| --- | --- |
| AI, graphs and modernization | LLM agents, model monitoring, Neo4j, Ab Initio modernization with PySpark |
| SQL and data modeling | SQL, Snowflake SQL, Spark SQL, BigQuery SQL, window functions, MERGE, dimensional modeling, slowly changing dimensions |
| Snowflake | Virtual warehouses, Snowpipe, Streams and Tasks, Time Travel, query profiling, masking and row access policies |
| Databricks | Apache Spark, PySpark, Delta Lake, Unity Catalog, Auto Loader, Change Data Feed, Databricks SQL |
| dbt | Sources, staging models, incremental models, snapshots, Jinja macros, data tests, source freshness, documentation and lineage |
| Distributed processing | Python, PySpark, Spark Structured Streaming, partitioning, skew mitigation, shuffle tuning |
| AWS | S3, Glue, EMR, Redshift, Lambda, Step Functions, EventBridge, Lake Formation, IAM, CloudWatch |
| Google Cloud | BigQuery, Dataflow, Dataproc, Pub/Sub, Cloud Composer |
| Streaming and ingestion | Kafka, Kinesis, change data capture (CDC), event-time windows, schema evolution, idempotent writes |
| Orchestration and recovery | Apache Airflow, Step Functions, dependency management, checkpoints, backfills and replay |
| Databases and migration | Oracle, Teradata, PostgreSQL, Hadoop, Hive, source-to-target validation |
| Governance and reliability | Data contracts, least-privilege access, column masking, lineage, reconciliation, freshness and completeness checks |

<p align="center"><a href="https://github.com/sandeepbandk?tab=repositories">Browse my repositories ↗</a></p>
