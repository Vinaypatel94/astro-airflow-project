from airflow.decorators import dag, task
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@dag(
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=['browser_test']
)
def my_custom_image_dag():

    @task
    def run_browser_task():
        # Headless mode setup 
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        # Binary automatically path mein mil jayegi kyunki humne image mein bundle ki hai
        driver = webdriver.Chrome(options=chrome_options)
        
        driver.get("https://www.google.com")
        title = driver.title
        print(f"Successfully opened: {title}")
        
        driver.quit()
        return title

    run_browser_task()

my_custom_image_dag()