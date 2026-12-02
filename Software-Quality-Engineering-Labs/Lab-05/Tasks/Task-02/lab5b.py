from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/dynamic-properties")

# Implicit Wait
start_time = time.time()

driver.implicitly_wait(10)

driver.find_element(By.ID, "enableAfter")

end_time = time.time()

implicit_time = end_time - start_time

print("Implicit Wait Time:", implicit_time, "seconds")

# Explicit Wait
driver.get("https://demoqa.com/dynamic-properties")

start_time = time.time()

wait = WebDriverWait(driver, 10)

wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

end_time = time.time()

explicit_time = end_time - start_time

print("Explicit Wait Time:", explicit_time, "seconds")

driver.quit()
