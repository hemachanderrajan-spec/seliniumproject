import time
from typing import Any

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import title_is

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
time.sleep(10)

# positive test cases
#Title of webpage
def test_title_of_homepage():
    assert driver.title == "Swag Labs"

#URL of homepage
def test_url_of_homepage():
    assert driver.current_url == "https://www.saucedemo.com/"

#Dashboard after login
def test_dashboard_url_after_login():
    driver.find_element(By.NAME, "user-name").send_keys("standard_user")
    driver.find_element(By.NAME, "password").send_keys("secret_sauce")
    driver.find_element(By.NAME, "login-button").click()
    time.sleep(3)
    assert driver.current_url == "https://www.saucedemo.com/inventory.html"

# Negative test cases
def test_wrong_password():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    time.sleep(10)
    driver.find_element(By.NAME, "user-name").send_keys("standard_user")
    driver.find_element(By.NAME, "password").send_keys("password@123")
    driver.find_element(By.ID, "login-button").click()
    error =driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
    assert error == "Epic sadface: Username and password do not match any user in this service"
    time.sleep(10)

def test_username_with_extra_space():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    time.sleep(10)
    driver.find_element(By.NAME, "user-name").send_keys("standard_user ")
    driver.find_element(By.NAME, "password").send_keys("password@123")
    driver.find_element(By.ID, "login-button").click()
    error = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
    assert error == "Login should fail when user name contains spaces"
    time.sleep(10)


def test_empty_fields():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    time.sleep(10)
    driver.find_element(By.ID, "login-button").click()
    error =driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
    assert error == "Epic sadface: Username is required"
    time.sleep(10)
