from airflow import DAG
from airflow.operators.python import PythonOperator,BranchPythonOperator
from datetime import datetime
from airflow.operators.empty import EmptyOperator

with DAG(
    dag_id="conditional_dag",
    start_date=datetime(2023, 1, 1),
    catchup=False,
) as dag:

    def task_a():
        print("Task A executed")

    def task_b():
        print("Task B executed")

    def task_c():
        print("Task C executed")

    def choose_branch():
        if datetime.now().weekday() == 2:  # wednesday
            return "task_b"
        else:
            return "task_c"

    task_a_operator = PythonOperator(
        task_id="task_a",
        python_callable=task_a,
    )

    task_b_operator = PythonOperator(
        task_id="task_b",
        python_callable=task_b,
    )

    task_c_operator = PythonOperator(
        task_id="task_c",
        python_callable=task_c,
    )
    end_task = EmptyOperator(
        task_id="end_task",
        trigger_rule="none_failed_min_one_success"  # This ensures that the end_task runs only if one of the branches is executed
    )

    choose_branch = BranchPythonOperator(
        task_id="choose_branch",
        python_callable=choose_branch,  # Change this to False to execute task_c instead of task_b
    )

    task_a_operator >> choose_branch >> [task_b_operator, task_c_operator] >> end_task
