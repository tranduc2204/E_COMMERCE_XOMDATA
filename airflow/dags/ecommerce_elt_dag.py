from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "you",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="ecommerce_elt_pipeline",
    default_args=default_args,
    description="Ingest e-commerce data from SQL Server to DuckDB and transform with dbt",
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=["ecommerce", "dlt", "dbt"],
) as dag:

    dlt_ingest = BashOperator(
        task_id="dlt_ingest_sqlserver_to_duckdb",
        bash_command="cd /opt/airflow && python ingestion/ingest_data.py",
    )

    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command="cd /opt/airflow/dbt_project && dbt run",
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command="cd /opt/airflow/dbt_project && dbt test",
    )

    dlt_ingest >> dbt_run >> dbt_test
