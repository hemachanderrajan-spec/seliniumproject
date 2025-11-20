import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import title_is

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
time.sleep(10)
#login
driver.find_element(By.NAME, "user-name").send_keys("standard_user")
driver.find_element(By.NAME, "password").send_keys("secret_sauce")
driver.find_element(By.NAME, "login-button").click()
time.sleep(10)
#Title
title = driver.title
print("title of webpage:", title)
time.sleep(10)

#current URL
current_url = driver.current_url
print("Current URL:", current_url)
time.sleep(10)

#Extract entire content of the webpage
text = driver.find_element(By.TAG_NAME,"html").text
print(text)
time.sleep(10)

#Save to text file
file_name = "webpage_task_10.txt"
with open(file_name, "w", encoding="utf-8") as file:
    file.write(text)

print(f"Webpage content saved to {file_name}")
time.sleep(10)