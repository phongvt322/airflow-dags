from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime


def say_hello():
    print("Hello from Kubernetes!")


with DAG(
    dag_id="hello_new_world",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:
    task = PythonOperator(
        task_id="say_hello_to_new_world",
        python_callable=say_hello,
    )
