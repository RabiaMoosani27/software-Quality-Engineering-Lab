from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")

inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print("Total text input elements:", len(inputs))

for element in inputs:
    print("Element ID:", element.get_attribute("id"))

driver.quit()