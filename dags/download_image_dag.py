from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
import pendulum
import requests
import os

# Function to download image
def download_image():
    # Direct image URL
    image_url = "https://wallpapercave.com/wp/wp14644504.jpg"
    
    # Astro project ke andar sync hone wala path
    save_path = "/usr/local/airflow/screenshots/wallpaper.jpg"

    # Browser headers (taki site block na kare)
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
    }

    # Create folder if it doesn't exist
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    print(f"Starting download from: {image_url}")
    
    response = requests.get(image_url, headers=headers, stream=True)

    if response.status_code == 200:
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
        print(f"Success! Image saved at {save_path}")
    else:
        print(f"Failed with status code: {response.status_code}")
        raise Exception(f"Failed to download image. Status: {response.status_code}")

# DAG Definition
default_args = {
    "owner": "vinay",
    "depends_on_past": False,
}

with DAG(
    dag_id="download_image_dag_v3",
    default_args=default_args,
    start_date=pendulum.datetime(2026, 3, 20, tz="UTC"),
    schedule=None,
    catchup=False,
    tags=['image_downloader'],
) as dag:

    download_task = PythonOperator(
        task_id="download_image_task",
        python_callable=download_image
    )