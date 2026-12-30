"""Example of DAG demonstrating the simplest use of the `@dag` decorator."""

from __future__ import annotations

# [START simplest_dag]
from airflow.sdk import dag, task


@dag
def my_first_dag():
    @task
    def my_task_1():
        print('My task 1 executed')

    @task
    def my_task_2():
        print('My task 2 executed')

    task1 = my_task_1()
    task2 = my_task_2()

    task1 >> task2

# [END simplest_dag]

my_first_dag()

