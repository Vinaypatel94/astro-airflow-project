from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
import pendulum

with DAG(
    dag_id="check_my_installations",
    start_date=pendulum.datetime(2026, 3, 24, tz="UTC"),
    schedule=None,
    catchup=False,
    tags=["audit", "docker"]
) as dag:

    verify_all = BashOperator(
        task_id="run_check",
        bash_command="""
            echo "--- Checking Chromium ---"
            which chromium && chromium --version || echo "Chromium NOT FOUND"

            echo "--- Checking Chromedriver ---"
            which chromedriver && chromedriver --version || echo "Driver NOT FOUND"

            echo "--- Checking XVFB ---"
            which Xvfb || echo "Xvfb NOT FOUND"

            echo "--- Checking Permissions ---"
            ls -ld /screenshots
            
            echo "--- Checking Env Variables ---"
            echo "CHROME_BIN: $CHROME_BIN"
            echo "CHROMEDRIVER_PATH: $CHROMEDRIVER_PATH"
        """
    )