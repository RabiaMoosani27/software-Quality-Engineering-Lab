
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()

driver.find_element(By.ID, "alertButton").click()
alert = driver.switch_to.alert
print(alert.text)
alert.accept()

driver.find_element(By.ID, "confirmButton").click()
alert = driver.switch_to.alert
print(alert.text)
alert.accept()

driver.find_element(By.ID, "promtButton").click()
alert = driver.switch_to.alert
print(alert.text)
alert.send_keys("Hello")
alert.accept()

time.sleep(2)
driver.quit()
