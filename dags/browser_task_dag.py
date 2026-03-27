from airflow import DAG
from airflow.operators.bash import BashOperator
import pendulum
from datetime import timedelta

default_args = {
    "owner": "vinay",
    "depends_on_past": False,
    "retries": 0,
}

with DAG(
    dag_id="browser_task_dag_v2",
    default_args=default_args,
    start_date=pendulum.datetime(2026, 3, 16, tz="UTC"),
    schedule=None,
    catchup=False,
) as dag:

    # Seedha python script run karein jo image ke andar COPY ho chuka hai
    run_browser_task = BashOperator(
        task_id="run_browser_script",
        # Astronomer mein default path /usr/local/airflow hota hai
        bash_command="python /usr/local/airflow/main.py",
        # Environment variables agar zaroori hon
        env={
            'CHROME_BIN': '/usr/bin/chromium',
            'CHROMEDRIVER_PATH': '/usr/bin/chromedriver'
        }
    )