from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/dynamic-properties")

wait = WebDriverWait(driver, 10)

# 1. Enable After button
button1 = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)
button1.click()
print("1. Enable After button clicked successfully")

# 2. Color Change button
button2 = wait.until(
    EC.element_to_be_clickable((By.ID, "colorChange"))
)
print("2. Color Change button is clickable")

# 3. Visible After button
button3 = wait.until(
    EC.element_to_be_clickable((By.ID, "visibleAfter"))
)
button3.click()
print("3. Visible After button clicked successfully")

print("All tasks completed successfully!")

driver.quit()
