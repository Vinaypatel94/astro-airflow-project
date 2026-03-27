import os
import time
from xvfbwrapper import Xvfb
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

# Start virtual display
vdisplay = Xvfb(width=1440, height=807, colordepth=16)
vdisplay.start()

# Set DISPLAY
os.environ["DISPLAY"] = f":{vdisplay.new_display}"

# Chrome options
options = Options()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--disable-software-rasterizer")
options.binary_location = "/usr/bin/chromium"

service = Service("/usr/bin/chromedriver")

try:
    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://www.google.com")
    time.sleep(2)
    driver.save_screenshot("/screenshots/google_test.png")
    print("Screenshot saved at /screenshots/google_test.png")
    print(f"Page Title: {driver.title}")
finally:
    driver.quit()
    vdisplay.stop()