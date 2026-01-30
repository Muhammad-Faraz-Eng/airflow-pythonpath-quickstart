from airflow import DAG 
from airflow.operators.python import PythonOperator
from datetime import datetime

from app.logic.hello import say_hello

def task_fn():
    print(say_hello())


with DAG(
    dag_id="failure_demo_dag",
    start_date=datetime(2026,1,29),
    schedule_interval=None,
    catchup=False
)as dag:
    t1 = PythonOperator(
        task_id='demo_task',
        python_callable=task_fn
    )

    t1