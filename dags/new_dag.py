from airflow import DAG
from datetime import datetime
from airflow.operators.empty import EmptyOperator

with DAG(
    dag_id="new_dag",
    start_date=datetime(2023, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    start_task = EmptyOperator(
        task_id="start_task"
    )

    end_task = EmptyOperator(
        task_id="end_task"
    )

    start_task >> end_task

