from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "mukesh",
    "retries": 1
}

with DAG(
    dag_id="enterprise_sales_etl",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    default_args=default_args
) as dag:

    load_staging = BashOperator(
        task_id="load_staging",
        bash_command="python3 /home/mukeshmuu/enterprise_dw/scripts/load_staging.py"
    )

    transform = BashOperator(
        task_id="transform_data",
        bash_command="python3 /home/mukeshmuu/enterprise_dw/scripts/transform.py"
    )

    load_staging >> transform
