from datetime import datetime, timedelta
from airflow.sdk import DAG
from airflow.sensors.time_delta import TimeDeltaSensor
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="sensor_operator_example",
    start_date=datetime(2023, 1, 1),
    catchup=False,
) as dag:

    wait_task = TimeDeltaSensor(
        task_id="wait_task_for_3_minutes",
        delta=timedelta(minutes=3),  # Wait for 3 minutes
        mode="reschedule"  # This allows the task to be rescheduled instead of failing if the condition is not met
    )

    after_wait = BashOperator(
        task_id="end_task",
        bash_command="echo '3 minutes have passed!'"
    )

    wait_task >> after_wait