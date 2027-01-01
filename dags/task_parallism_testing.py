from airflow.sdk import DAG
from datetime import datetime
import time
from airflow.operators.python import PythonOperator

def execute_task(task_number):
    print(f"Executing task_{task_number}")
    time.sleep(60)  # Simulate a task taking some time to complete
    print(f"Completed task_{task_number}")

with DAG(
    dag_id = 'task_parallelism_testing',
    schedule=None,
    start_date = datetime(2024, 6, 1),
    catchup=False,
    max_active_tasks=100,
    tags=['parallelism','Learning']

) as dag:

    for i in range(1,100):
        task = PythonOperator(
            task_id=f'task_{i}',
            python_callable=execute_task,
            op_kwargs={'task_number': i}
        )
