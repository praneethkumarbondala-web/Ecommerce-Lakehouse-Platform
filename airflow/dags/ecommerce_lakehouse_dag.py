
from datetime import datetime, timedelta

from airflow import DAG
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator
from airflow.operators.empty import EmptyOperator

AWS_REGION = "ap-southeast-2"

default_args = {
    "owner": "data-engineering",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="ecommerce_lakehouse_pipeline",
    default_args=default_args,
    description="E-Commerce Bronze to Silver to Gold using AWS Glue",
    start_date=datetime(2026, 12, 17),
    schedule=None,
    catchup=False,
    tags=["ecommerce", "aws", "glue", "lakehouse"],
) as dag:

    start = EmptyOperator(task_id="start")

    bronze_to_silver = GlueJobOperator(
        task_id="bronze_to_silver",
        job_name="ecommerce-bronze-to-silver",
        region_name=AWS_REGION,
        wait_for_completion=True,
    )

    silver_to_gold = GlueJobOperator(
        task_id="silver_to_gold",
        job_name="ecommerce-silver-to-gold-script",
        region_name=AWS_REGION,
        wait_for_completion=True,
    )

    end = EmptyOperator(task_id="end")

    start >> bronze_to_silver >> silver_to_gold >> end
