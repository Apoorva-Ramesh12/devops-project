from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.binary_location = "/usr/bin/chromium"
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

driver.get("file:///home/ec2-user/devops-project/index.html")

title = driver.find_element(By.TAG_NAME, "h1").text

assert "DevOps" in title
print("Test Passed")

driver.quit()
