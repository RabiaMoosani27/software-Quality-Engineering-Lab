from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()

driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert
alert.send_keys("Rabia")
alert.accept()

result = driver.find_element(By.ID, "promptResult").text
print("Result:", result)

if "Rabia" in result:
    print("Name is correct")
else:
    print("Name is incorrect")

driver.quit()
