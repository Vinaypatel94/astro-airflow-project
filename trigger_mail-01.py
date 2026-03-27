import requests
import datetime

URL = "https://cmmykreel0cmk01puotiqwms7.s7.astronomer.run/dtiqwms7/api/v2/dags/email_image_dag_v3/dagRuns"

API_KEY = "api token"
def trigger_dag():

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }

    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    # 70pratyush@gmail.com
    
    data = {
        "logical_date": now,
        "conf": {
            "email": "admin@glingtech.com",  
            "image_url": "https://wallpapercave.com/wp/wp14644504.jpg"  
        }
    }

    response = requests.post(URL, json=data, headers=headers)

    if response.status_code in [200, 201]:
        print("DAG Triggered Successfully!")
        print(response.json())
    else:
        print(f"Error: {response.status_code}")
        print(response.text)


if __name__ == "__main__":
    trigger_dag()