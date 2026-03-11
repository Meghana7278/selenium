from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Initialize the Chrome driver
driver = webdriver.Chrome()

# Open a demo login page
driver.get("https://the-internet.herokuapp.com/login")

# Maximize window
driver.maximize_window()

# Locate username and password fields
username_field = driver.find_element(By.ID, "username")
password_field = driver.find_element(By.ID, "password")

# Enter credentials
username_field.send_keys("tomsmith")
password_field.send_keys("SuperSecretPassword!")

# Submit the form
password_field.send_keys(Keys.RETURN)

# Wait for page to load
time.sleep(2)

# Check login success message
message = driver.find_element(By.ID, "flash").text
print("Login message:", message)

# Close browser
driver.quit()

#python test_login.py