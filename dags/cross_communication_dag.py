from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

with DAG(
    dag_id="cross_communication_dag",
    start_date=datetime(2023, 1, 1),
    catchup=False,
) as dag:

    def task_a(**context):
        nums=list(range(1, 11))
        context["ti"].xcom_push(key="nums", value=nums)
        print("Task number list created")

    def task_b(**context):
        nums = context["ti"].xcom_pull(key="nums")
        print(f"Task B sum of {nums} =: {sum(nums)}")

    task_a_operator = PythonOperator(
        task_id="task_a",
        python_callable=task_a,
    )

    task_b_operator = PythonOperator(
        task_id="task_b",
        python_callable=task_b,
    )

    task_a_operator >> task_b_operator