
FROM apache/airflow:3.1.0-python3.12

USER airflow

WORKDIR /opt/airflow

ENV PIP_DEFAULT_TIMEOUT=180
ENV PIP_RETRIES=10

COPY --chown=airflow:root requirements.txt /tmp/requirements.txt
COPY --chown=airflow:root requirements-dbt.txt /tmp/requirements-dbt.txt

RUN --mount=type=cache,target=/home/airflow/.cache/pip,uid=50000,gid=0 \
    python -m venv /opt/airflow/venv-ingestion \
    && /opt/airflow/venv-ingestion/bin/pip install \
    -r /tmp/requirements.txt

RUN --mount=type=cache,target=/home/airflow/.cache/pip,uid=50000,gid=0 \
    python -m venv /opt/airflow/venv-dbt \
    && /opt/airflow/venv-dbt/bin/pip install \
    -r /tmp/requirements-dbt.txt

WORKDIR /opt/airflow/cdebite

COPY --chown=airflow:root ingestion/ ./ingestion/
COPY --chown=airflow:root dbt/cdebite/ ./dbt/cdebite/
COPY --chown=airflow:root airflow/dags/ /opt/airflow/dags/

RUN chmod -R g+rwX /opt/airflow/cdebite/dbt/cdebite
