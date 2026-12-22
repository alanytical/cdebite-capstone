# CDEBite — Unified Data Platform

**Core Data Engineers (CDE) | Cohort 3 | Individual Capstone Project**

An end-to-end data engineering pipeline for an on-demand food delivery business, integrating PostgreSQL, Amazon S3 and Google Sheets into a centralized Snowflake data warehouse for dimensional analytics.

## 1. Project background

CDEBite is a food delivery platform headquartered in Lisbon, Portugal, operating across Lisbon, Porto, Braga and Coimbra. Its transactional, application, courier and commercial data is distributed across multiple source systems, making reliable cross-functional reporting difficult.

The project brings these sources into one data platform to support analysis of order performance, payment retries, delivery delays, promotions, refunds, restaurant commissions, courier operations and application engagement.

The objective is to create a repeatable, orchestrated pipeline with raw data preservation, a centralized warehouse, tested analytical models, infrastructure as code and automated code quality checks and image publishing.

Assignment reference: [CDE Cohort 3 Capstone Project](https://github.com/coredataengineers/CDE-Capstone-Project-Cohort-3).

## 2. Architecture
### High-Level Architecture

![CDEBite Data Engineering Architecture](docs/architecture.png)

### Detailed Technical Architecture

```mermaid
flowchart TD
    PG[Supabase PostgreSQL] --> EXT[Python extraction]
    S3[Source S3 Parquet files] --> EXT
    GS[Private Google Sheets] --> EXT
    SSM[AWS SSM Parameter Store] -. Database credentials .-> EXT
    EXT --> LOCAL[Local raw Parquet files]
    LAKE[Amazon S3 raw data lake] -. Restore PostgreSQL snapshots .-> EXT
    LOCAL -->|Checksum-based upload| LAKE
    LAKE -->|Python transfer| STAGE[Snowflake internal stage]
    STAGE -->|COPY INTO and validated table replacement| RAW[Snowflake RAW schema]
    RAW --> STG[dbt STAGING views]
    STG --> INT[dbt INTERMEDIATE views]
    STG --> MART[dbt MARTS tables]
    INT --> MART
    MART --> BI[Downstream analytics]
    DBT[dbt data tests] -. Validate models .-> STG
    DBT -. Validate models .-> INT
    DBT -. Validate models .-> MART
    AF[Apache Airflow] -. Orchestrates .-> EXT
    AF -. Orchestrates .-> LAKE
    AF -. Orchestrates .-> RAW
    AF -. Runs dbt build .-> DBT
    AF -. Failure alert .-> TG[Telegram]
    TF[Terraform] -. Provisions .-> LAKE
    TF -. Provisions warehouse resources .-> RAW
    GIT[GitHub repository] --> CI[GitHub Actions lint and unit tests]
    CI --> DOCKER[Docker image build]
    DOCKER --> GHCR[GitHub Container Registry]
```

The pipeline follows an extract, load and transform (ELT) approach. Source data is preserved in Parquet in S3 before loading into Snowflake. Business transformations are executed inside the warehouse using dbt. Python performs the transfer through a Snowflake internal stage, avoiding the need to create an additional AWS IAM integration role in the supplied account.

Airflow orchestrates runtime processing. GitHub Actions independently checks and packages the source code; it does not run the cloud data pipeline.

## 3. Source datasets

The initial source inventory contains 12 datasets and 235,793 raw records. Counts below are from the initial extraction and reconciliation, not live totals.

| Source | Dataset | Raw records |
|---|---|---:|
| PostgreSQL | users | 2,000 |
| PostgreSQL | restaurants | 120 |
| PostgreSQL | couriers | 150 |
| PostgreSQL | orders | 15,500 |
| PostgreSQL | order_items | 38,754 |
| PostgreSQL | payments | 17,327 |
| S3 | app_events | 77,490 |
| S3 | driver_gps_pings | 80,073 |
| Google Sheets | courier_shifts_incentives | 3,472 |
| Google Sheets | marketing_campaigns_promos | 5 |
| Google Sheets | restaurant_commission_contracts | 240 |
| Google Sheets | support_refunds_disputes | 662 |
| **Total** | **12 datasets** | **235,793** |

The source S3 files are organized into daily partitions covering October 2026. Four Google Sheets were copied to a private Google account and shared with a read-only service account. The project uses the supplied capstone datasets as synthetic data.

## 4. Technology choices

| Technology | Purpose and rationale |
|---|---|
| Python 3.12 | Readable extraction, validation, file handling and warehouse loading scripts. |
| pandas and PyArrow | DataFrame processing and Parquet reading/writing. |
| psycopg2 | PostgreSQL connectivity. |
| boto3, Amazon S3 and SSM | Source access, raw object storage, snapshot recovery and secure retrieval of database credentials. |
| gspread and Google service account | Programmatic read-only access to private Google Sheets. |
| Snowflake | Central SQL warehouse with separate compute and storage, selected within the available AWS access constraints. |
| dbt Core and dbt-snowflake | Modular SQL transformations, dependency management, dimensional modeling and data tests. |
| Apache Airflow 3.1.0 | Scheduling, dependencies, retries and failure callbacks. |
| Telegram Bot API | Failure notifications. |
| Terraform | Reproducible provisioning of project-owned S3 and Snowflake resources. |
| Docker and Docker Compose | Packaging the Airflow runtime and application dependencies. |
| Git, GitHub and GitHub Actions | Version control, automated linting, testing and image publishing. |
| Ruff and unittest | Python code quality and automated unit tests. |
| GitHub Container Registry (GHCR) | Cloud storage for versioned Docker images. |

Separate Python virtual environments are used for ingestion, dbt and local Airflow to reduce dependency conflicts.

## 5. Project structure

```text
cdebite-capstone/
├── .github/workflows/ci-cd.yml      # CI checks and image publishing
├── .env.example                    # Environment variable template
├── .gitignore                      # Excludes secrets and generated files
├── .dockerignore                   # Excludes sensitive/unneeded build files
├── Dockerfile                      # Application image definition
├── docker-compose.yml              # Local container configuration
├── requirements.txt                # Ingestion dependencies
├── requirements-dbt.txt            # dbt dependencies
├── airflow/
│   └── dags/cdebite_pipeline.py      # End-to-end Airflow DAG
├── ingestion/
│   ├── credentials.py              # Database credentials from SSM
│   ├── postgres_connection.py
│   ├── postgres_ingestion.py
│   ├── google_sheets_config.py
│   ├── google_sheets_connection.py
│   ├── google_sheets_ingestion.py
│   ├── s3_ingestion.py              # Source event extraction
│   ├── storage_config.py
│   ├── s3_storage.py                # Checksum-aware raw upload
│   ├── upload_raw_data.py
│   ├── s3_download.py
│   ├── restore_snapshot.py          # Restore raw PostgreSQL snapshots
│   ├── s3_discovery.py
│   ├── snowflake_config.py
│   ├── snowflake_connection.py
│   ├── snowflake_storage.py        # S3-to-stage file transfer
│   ├── snowflake_loader.py         # Validated warehouse table loading
│   └── warehouse_ingestion.py
├── dbt/cdebite/
│   ├── dbt_project.yml
│   ├── profiles.example.yml
│   ├── macros/
│   ├── models/
│   │   ├── staging/
│   │   ├── intermediate/
│   │   └── marts/
│   └── tests/
├── terraform/
│   ├── bootstrap/                  # Remote state bucket
│   ├── infrastructure/             # Raw data lake and remote backend
│   └── snowflake/                  # Warehouse, database, schemas, stage and format
└── tests/
    ├── unit/                        # Automated tests for CI
    └── manual/                      # Integration and development checks
```

The local `data/`, `secrets/`, virtual environments, real dbt profile, environment file and Terraform state files are intentionally excluded from Git.

## 6. Ingestion and raw storage

### PostgreSQL

- Retrieves connection credentials from AWS Systems Manager Parameter Store in Frankfurt (`eu-central-1`).
- Uses `updated_at` watermarks for orders, users, restaurants and payments. The previous snapshot is restored from the raw data lake when available.
- Includes the watermark boundary when extracting records and merges them by primary key, retaining the latest extracted version of each record.
- Refreshes couriers and order items in full because their source schemas do not provide an update watermark.
- Validates primary keys and writes Parquet snapshots using temporary files before replacing the final files.

### Source S3

- Uses a paginator to discover Parquet files under each source dataset prefix.
- Preserves the source partition structure locally.
- Skips existing local files whose sizes match the source objects, reducing repeated downloads.
- A size-only comparison cannot detect every content change; stronger source checksums or version tracking are future improvements.

### Google Sheets

- Uses a service account with read-only spreadsheet access and environment-configured spreadsheet IDs.
- Extracts complete sheet snapshots, retaining source values for later standardization.

### Raw data lake

The raw S3 layer stores Parquet files in source-specific paths beneath `raw/`. The initial extraction produced 72 Parquet files. Uploads compare SHA-256 checksums stored in S3 object metadata to skip unchanged content. S3 also exposes each object's `LastModified` timestamp as object-level load-time metadata, together with the object key and size. A read-only Boto3 verification on December 22, 2026 returned all 72 expected objects; three sampled Google Sheets Parquet objects had last-write timestamps on December 21, 2026 (04:07:28–04:07:31 UTC). These timestamps identify the most recent write to S3, not the extraction time of individual records or the Snowflake load time. Unchanged files retain their existing upload timestamps. A dedicated per-record ingestion timestamp and durable batch-level audit history have not been implemented.

## 7. Warehouse loading

Snowflake contains the `CDEBITE_DB` database with four schemas: `RAW`, `STAGING`, `INTERMEDIATE` and `MARTS`.

Python discovers raw Parquet objects in S3, downloads each file into a temporary directory, counts its rows from Parquet metadata and uploads the file to a batch-specific path within the Snowflake internal stage.

For each dataset:

1. Infer the raw table structure from Parquet.
2. Load files into a replacement table with Snowflake `COPY INTO`.
3. Compare the loaded count against the expected Parquet row count.
4. Replace the current target using a table swap only after validation succeeds.
5. Remove the staged files after a successful load.

This approach avoids accumulating duplicate rows on repeated loads and protects the existing target table when validation fails. The swap is atomic per table, not across all 12 datasets. The warehouse refresh currently replaces complete raw tables rather than applying incremental warehouse merges.

## 8. Data transformation and dimensional modeling

The dbt project contains 25 models: 12 staging views, six intermediate views and seven analytical mart tables.

| Layer | Models | Purpose |
|---|---:|---|
| STAGING | 12 | Type casting, normalization, standardization and deduplication. |
| INTERMEDIATE | 6 | Order-level aggregation, delivery timing, promotions, refunds and commission enrichment. |
| MARTS | 7 | Analytics-ready facts, dimensions and daily aggregates. |

### Analytical models

| Model | Grain | Purpose |
|---|---|---|
| `fct_orders` | One row per order | Consolidates order, item, payment, refund, delivery, promotion and commission attributes. |
| `dim_users` | One row per user | Customer analysis without names, email addresses or phone numbers in the mart. |
| `dim_restaurants` | One row per restaurant | Restaurant and cuisine analysis. |
| `dim_couriers` | One row per courier | Courier analysis without names or phone numbers in the mart. |
| `fct_courier_shifts` | One row per shift | Shift duration and estimated compensation analysis. |
| `mart_daily_app_engagement` | Date, city and device | Daily application engagement reporting. |
| `mart_daily_courier_gps` | Date and courier | Daily courier telemetry reporting. |

Order-level intermediate models aggregate one-to-many records before joining them into `fct_orders`, reducing the risk of multiplying order rows and monetary amounts. Contract and promotion matching uses order dates and applicable business attributes. Where multiple records qualify, a deterministic latest-effective-record rule is used in the relevant model.

An initial GPS uniqueness test identified 832 repeated ping IDs. Investigation found repeated receptions of the same event; the staging model retains the record with the latest `received_at` value for each ping ID. The initial raw GPS count of 80,073 rows is therefore reduced to 79,241 distinct ping IDs in staging. Raw data is preserved separately.

The marts provide a foundation for business analysis. They do not claim to implement a complete net contribution margin model, validated marketing attribution or causal analysis of delivery delays.

## 9. Orchestration

The DAG `cdebite_pipeline` is scheduled at 06:00 UTC daily (07:00 in Nigeria).

```mermaid
flowchart LR
    P[extract_postgres] --> U[upload_raw_data]
    S[extract_s3] --> U
    G[extract_google_sheets] --> U
    U --> W[load_snowflake]
    W --> D[run_dbt]
```

The three source extraction tasks can run in parallel. Uploading begins after all three succeed, followed by Snowflake loading and `dbt build`.

- Two retries per task, with a five-minute delay.
- `catchup=False` prevents automatic historical backfills.
- `max_active_runs=1` prevents overlapping DAG runs.
- A Telegram failure callback reports DAG, task and run identifiers after a task reaches the failed state.
- Callback errors are handled without logging the full exception, reducing the risk of exposing the bot token.

A complete scheduled six-task run succeeded on December 22, 2026. The DAG was paused after validation to avoid unnecessary cloud processing. The Telegram callback was separately tested by invoking it with a simulated task context; automatic delivery on a genuine Airflow task failure has not been independently demonstrated.

## 10. Infrastructure and security

Terraform is divided into three configurations:

| Configuration | Resources and state |
|---|---|
| `terraform/bootstrap` | S3 Terraform state bucket with encryption, versioning and public access blocking. Bootstrap state is local. |
| `terraform/infrastructure` | Raw S3 bucket with encryption and public access blocking. State is stored in the S3 backend with locking. |
| `terraform/snowflake` | X-Small warehouse, database, four schemas, internal stage and Parquet file format. State is currently local. |

The Snowflake warehouse uses automatic suspension after 60 seconds of inactivity and automatic resume. Existing source infrastructure, AWS IAM access, Google service account setup and Snowflake account/key registration are external prerequisites rather than resources created by these Terraform configurations.

Security measures include externalized credentials, AWS SSM, Google read-only access, Snowflake key-pair authentication, S3 encryption and public access blocking, Git exclusions, and read-only credential mounts in Docker Compose. Runtime secrets are not needed by the CI tests or image build. GitHub Actions uses its built-in token to publish images.

Public access blocking is not equivalent to isolation from other authorized IAM users in a shared AWS account. The capstone uses the existing granted AWS access and a Snowflake administrative role; finer-grained IAM and Snowflake roles are future hardening steps.

## 11. Setup and execution

### Prerequisites

- Linux or WSL with Git, Python 3.12, `uv`, AWS CLI and Terraform.
- Docker with Compose for container execution.
- Authorized access to the supplied PostgreSQL database, source S3 bucket and SSM parameter in `eu-central-1`.
- A Google Cloud service account with Sheets API access and read-only access to the four private spreadsheet copies.
- A Snowflake account with a registered RSA public key and appropriate permissions to provision or use the project resources.
- A Telegram bot token and chat ID for failure notifications.
- Access to the private GitHub repository and container package.

### 11.1 Clone the repository and prepare configuration

```bash
git clone https://github.com/alanytical/cdebite-capstone.git
cd cdebite-capstone
cp .env.example .env
mkdir -p secrets
chmod 700 secrets
chmod 600 .env
cp dbt/cdebite/profiles.example.yml dbt/cdebite/profiles.yml
chmod 600 dbt/cdebite/profiles.yml
```

Fill in `.env` and the copied dbt profile with the authorized environment's values. Configure AWS credentials using the normal AWS credential chain (for example, an authorized local AWS profile). Store the Google service account JSON at `secrets/service_account.json` and the matching Snowflake private key at `secrets/snowflake_private_key.p8`. Restrict access to these files. Set `SNOWFLAKE_PRIVATE_KEY_PATH` to the correct absolute path for local dbt execution. Review environment-specific bucket names, region, account identifiers and paths before using a different environment.

Do not add actual secrets or downloaded data to Git.

### 11.2 Install dependencies

From the repository root:

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt

uv venv --python 3.12 .venv-dbt
uv pip install --python .venv-dbt/bin/python -r requirements-dbt.txt

uv venv --python 3.12 .venv-airflow
uv pip install --python .venv-airflow/bin/python "apache-airflow==3.1.0" \
  --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.1.0/constraints-3.12.txt"
```

Load environment variables into the current shell:

```bash
set -a
source .env
set +a
```

### 11.3 Infrastructure provisioning

For a new authorized environment, review all Terraform resource names, account settings, permissions and backend settings before provisioning. S3 bucket names are globally unique and the project configuration must be adapted if reused in another account.

The provisioning order is `terraform/bootstrap`, `terraform/infrastructure`, then `terraform/snowflake`. Within each directory, initialize, validate and review a plan:

```bash
terraform init
terraform validate
terraform plan
```

Apply only a reviewed plan in an authorized environment. Existing resources should be managed with their existing state; do not recreate the infrastructure or apply a fresh state blindly. Snowflake provider environment variables are supplied through the configured `.env` file, and the private key path must be valid. The bootstrap configuration must be completed before initializing the S3 backend for the infrastructure configuration.

### 11.4 Run local code checks

From the project root:

```bash
source .venv/bin/activate
uv pip install ruff==0.17.8
ruff check --select E4,E7,E9,F,I001,LOG015,BLE001,SIM102 ingestion airflow/dags tests
python -m unittest discover -s tests/unit -v
```

These checks do not run the cloud data pipeline. The scripts in `tests/manual/` are separate integration and development checks; some require fixtures or modify cloud resources. Do not run the entire manual directory as a unit test suite.

### 11.5 Run the locally verified Airflow setup

Open a terminal from the repository root:

```bash
source .venv-airflow/bin/activate
export AIRFLOW_HOME="$PWD/airflow/local"
export AIRFLOW__CORE__LOAD_EXAMPLES=False
export AIRFLOW__CORE__DAGS_FOLDER="$PWD/airflow/dags"
export AIRFLOW__CORE__DAGS_ARE_PAUSED_AT_CREATION=True
export CDEBITE_PROJECT_DIR="$PWD"
export CDEBITE_PYTHON="$PWD/.venv/bin/python"
export CDEBITE_DBT="$PWD/.venv-dbt/bin/dbt"
set -a
source .env
set +a
airflow standalone
```

Open `http://localhost:8080` and sign in with the generated local Airflow credentials. Enable or trigger `cdebite_pipeline` only after verifying the source connections, infrastructure, environment variables and dbt profile. Pause the DAG after validation if further scheduled runs are not needed.

This is the development runtime used for the successful end-to-end execution, not a production Airflow deployment.

### 11.6 Container packaging

The Dockerfile uses the Apache Airflow 3.1.0 Python 3.12 base image and installs ingestion and dbt dependencies in separate virtual environments. It packages the runtime ingestion modules, dbt models and Airflow DAG. Compose mounts credentials, the local dbt profile and runtime directories rather than embedding secrets into the image.

To prepare a local container run, verify the `.env` file, credentials, profile, host UID and mount paths. From the repository root:

```bash
mkdir -p airflow/logs airflow/state data
docker compose config --quiet
docker compose up -d --build
```

The configured host port is `8081` (`http://localhost:8081`). Stop the container when no longer needed with `docker compose down`.

The application image was built successfully and published to GHCR. However, the local Docker Desktop/WSL Airflow runtime encountered startup and responsiveness problems. Containerized end-to-end execution is not claimed as verified; the successful full pipeline used the separate local Python environments described above.

The published image is `ghcr.io/alanytical/cdebite-airflow:latest`. Access requires permission to the private package. Commit-SHA tags are also published for version-specific retrieval.

## 12. Testing and CI/CD

The project has three automated Python unit tests for the PostgreSQL merge logic, covering inserts/updates, empty incoming data and repeated records. All three passed locally. Ruff linting passed using the same explicitly selected rules configured in CI.

The dbt project defines 67 data tests covering uniqueness, non-null keys, relationships and preservation of source orders in the order fact. `dbt build` runs the transformations and their tests. The initial GPS uniqueness issue was investigated and corrected; a subsequent complete Airflow run finished successfully.

GitHub Actions runs on pushes and pull requests targeting `main`, and on manual dispatch. The updated workflow installs dependencies, runs Ruff and executes the unit tests. On eligible successful main-branch runs, it builds the Docker image and publishes `latest` and commit-SHA tags to GHCR. Pull requests do not publish images.

Both the initial and lint-enabled CI/CD runs completed successfully. The [lint-enabled run #2](https://github.com/alanytical/cdebite-capstone/actions/runs/51157856345), triggered by commit `661c94c` on December 22, 2026, finished in 3 minutes 25 seconds. The test job (including Ruff and unit tests) completed in 25 seconds, and the Docker build-and-publish job completed in 2 minutes 44 seconds. The workflow performs automated delivery to a registry, not deployment to a running cloud Airflow environment.

- [GitHub Actions](https://github.com/alanytical/cdebite-capstone/actions)
- [Container package](https://github.com/users/alanytical/packages/container/package/cdebite-airflow)

## 13. Implementation results

| Measure | Result |
|---|---|
| Integrated source datasets | 12 |
| Initial raw records | 235,793 |
| Initial Parquet files | 72 |
| Unchanged raw files skipped on repeated upload | 72 |
| Snowflake raw tables | 12 |
| dbt models | 25 |
| dbt data tests defined | 67 |
| Airflow tasks in successful scheduled run | 6 |
| Python unit tests passed | 3 |
| Python linting | Passed locally and in CI |
| Updated CI/CD run | Successful (3m 25s) |
| S3 load-time metadata | 72 objects listed; timestamps verified on three samples |
| GPS repeated IDs resolved in staging | 832 |

The initial Snowflake raw counts were reconciled with the extracted data. These are development validation results rather than a production service-level guarantee.

## 14. Limitations and future improvements

- Add explicit per-batch ingestion metadata and a durable audit log; current raw tracking consists of object upload timestamps and SHA-256 metadata.
- Migrate Snowflake Terraform state to a suitably protected cloud backend after reviewing sensitive state content and access controls. The AWS infrastructure backend is already remote.
- Improve incremental extraction for late-arriving updates, deletions and schema changes. The warehouse currently performs full-table refreshes.
- Replace source S3 size-only comparison with stronger change detection.
- Add cross-dataset load consistency, recovery and failed-stage cleanup.
- Expand automated integration, data quality, financial reconciliation and composite-grain testing.
- Replace broad development privileges with least-privilege runtime roles and improve PostgreSQL server identity verification.
- Resolve Docker runtime startup issues and verify end-to-end execution from the published image.
- Use a production-grade Airflow deployment and metadata database for operational use.
- Expand the marts into validated profitability, marketing attribution and operational dashboards.

## 15. Project conclusion

CDEBite now has an implemented and locally validated multi-source pipeline from extraction through raw cloud storage, Snowflake loading, dbt transformations and analytical models. Airflow orchestrates the workflow, Terraform manages project-owned infrastructure, and GitHub Actions automates code checks and container image delivery. The project demonstrates core end-to-end data engineering practices while documenting the remaining work required for production readiness.
