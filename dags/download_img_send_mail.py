###### email and password hardcode #############################

# from airflow import DAG
# from airflow.providers.standard.operators.python import PythonOperator
# import pendulum
# import requests
# import os
# import smtplib
# from email.message import EmailMessage

# def download_and_email():
#     # 1. Download Path
#     image_url = "https://wallpapercave.com/wp/wp14644504.jpg"
#     save_path = "/tmp/wallpaper.jpg" # Cloud par /tmp safe hota hai
    
#     headers = {"User-Agent": "Mozilla/5.0"}
#     response = requests.get(image_url, headers=headers)
    
#     if response.status_code == 200:
#         with open(save_path, "wb") as f:
#             f.write(response.content)
#         print("Image downloaded successfully.")
        
#         # 2. Email Configuration
#         EMAIL_ADDRESS = "vp023405@gmail.com" 
#         EMAIL_PASSWORD = "<app password>"    
        
#         msg = EmailMessage()
#         msg['Subject'] = 'Astro Cloud: Your Downloaded Image'
#         msg['From'] = EMAIL_ADDRESS
#         msg['To'] = "vinaypate94@gmail.com"
#         msg.set_content('Hello Vinay, here is the image you requested from the cloud.')

#         # 3. Attachment add karein
#         with open(save_path, 'rb') as f:
#             file_data = f.read()
#             msg.add_attachment(file_data, maintype='image', subtype='jpeg', filename='wallpaper.jpg')

#         # 4. Send Email via Gmail SMTP
#         with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
#             smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
#             smtp.send_message(msg)
#         print("Email sent successfully!")
#     else:
#         raise Exception("Download failed")

# with DAG(
#     dag_id="email_image_dag_v1",
#     start_date=pendulum.datetime(2026, 3, 24, tz="UTC"),
#     schedule=None,
#     catchup=False
# ) as dag:

#     send_task = PythonOperator(
#         task_id="download_and_send_email",
#         python_callable=download_and_email
#     )

###########################################################################################
# email password configure in astronomer connection  ##
###########################################################################################

# from airflow import DAG
# from airflow.providers.standard.operators.python import PythonOperator
# from airflow.hooks.base import BaseHook  # connection ke liye
# import pendulum
# import requests
# import os
# import smtplib
# from email.message import EmailMessage

# def download_and_email():
#     # 1. Download Path
#     image_url = "https://wallpapercave.com/wp/wp14644504.jpg"
#     save_path = "/tmp/wallpaper.jpg"  # Cloud me /tmp use karna sahi hai
    
#     headers = {"User-Agent": "Mozilla/5.0"}
#     response = requests.get(image_url, headers=headers)
    
#     if response.status_code == 200:
#         with open(save_path, "wb") as f:
#             f.write(response.content)
#         print("Image downloaded successfully.")
        
#         # Airflow Connection use karo (IMPORTANT CHANGE)
#         conn = BaseHook.get_connection("my_gmail_conn")  
#         EMAIL_ADDRESS = conn.login
#         EMAIL_PASSWORD = conn.password
        
#         msg = EmailMessage()
#         msg['Subject'] = 'Astro Cloud: Your Downloaded Image'
#         msg['From'] = EMAIL_ADDRESS
#         msg['To'] = "vinaypate94@gmail.com"
#         msg.set_content('Hello Vinay, here is the image you requested from the cloud.')

#         # 3. Attachment
#         with open(save_path, 'rb') as f:
#             file_data = f.read()
#             msg.add_attachment(file_data, maintype='image', subtype='jpeg', filename='wallpaper.jpg')

#         # SMTP details connection se lo (IMPORTANT CHANGE)
#         with smtplib.SMTP_SSL(conn.host, conn.port) as smtp:
#             smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
#             smtp.send_message(msg)

#         print("Email sent successfully!")

#     else:
#         raise Exception("Download failed")

# with DAG(
#     dag_id="email_image_dag_v2",  
#     start_date=pendulum.datetime(2026, 3, 24, tz="UTC"),
#     schedule=None,
#     catchup=False
# ) as dag:

#     send_task = PythonOperator(
#         task_id="download_and_send_email",
#         python_callable=download_and_email
#     )


############################################################################
############# using api trigger ##########


from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk.bases.hook import BaseHook   
from airflow.operators.python import get_current_context  

import pendulum
import requests
import os
import smtplib
from email.message import EmailMessage

def download_and_email():

    # API se data lena
    context = get_current_context()  #runtime parameters access
    conf = context["dag_run"].conf

    image_url = conf.get("image_url")
    to_email = conf.get("email")

    #Download Path
    save_path = "/tmp/wallpaper.jpg"
    
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(image_url, headers=headers)
    
    if response.status_code == 200:
        with open(save_path, "wb") as f:
            f.write(response.content)
        print("Image downloaded successfully.")
        
        # Airflow Connection
        conn = BaseHook.get_connection("my_gmail_conn")  
        EMAIL_ADDRESS = conn.login
        EMAIL_PASSWORD = conn.password
        
        msg = EmailMessage()
        msg['Subject'] = 'Astro Cloud: Your Downloaded Image'
        msg['From'] = EMAIL_ADDRESS
        
        msg['To'] = to_email
        
        msg.set_content('Hello Vinay, here is the image you requested from the cloud.')

        # Attachment
        with open(save_path, 'rb') as f:
            file_data = f.read()
            msg.add_attachment(file_data, maintype='image', subtype='jpeg', filename='wallpaper.jpg')

        #  IMPORTANT FIX (SSL issue avoid)
        # Agar port 465 hai → SMTP_SSL use karo
        # Agar port 587 hai → SMTP + starttls()

        if conn.port == 465:
            # SSL
            with smtplib.SMTP_SSL(conn.host, conn.port) as smtp:
                smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                smtp.send_message(msg)
        else:
            # TLS
            with smtplib.SMTP(conn.host, conn.port) as smtp:
                smtp.starttls()
                smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                smtp.send_message(msg)

        print("Email sent successfully!")

    else:
        raise Exception("Download failed")


with DAG(
    dag_id="email_image_dag_v3",  
    start_date=pendulum.datetime(2026, 3, 24, tz="UTC"),
    schedule=None,  
    catchup=False
) as dag:

    send_task = PythonOperator(
        task_id="download_and_send_email",
        python_callable=download_and_email
    )