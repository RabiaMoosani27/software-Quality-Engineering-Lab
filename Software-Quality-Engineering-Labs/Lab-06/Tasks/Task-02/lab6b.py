from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.python.org")

# Find header section
header = driver.find_element(By.ID, "touchnav-wrapper")

# Take screenshot of header only
header.screenshot("header.png")

print("Header screenshot saved successfully")

driver.quit()
