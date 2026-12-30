# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
"""Example DAG demonstrating the simplest use of the `@dag` decorator."""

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

