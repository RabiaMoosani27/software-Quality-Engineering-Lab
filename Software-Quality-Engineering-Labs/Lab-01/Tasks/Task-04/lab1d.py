from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.google.com")
time.sleep(2)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.wikipedia.org")
time.sleep(2)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.back()
time.sleep(2)
print("\n--- After Back ---")
print("Title:", driver.title)

driver.forward()
time.sleep(2)
print("\n--- After Forward ---")
print("Title:", driver.title)

driver.refresh()
time.sleep(2)
print("\n--- After Refresh ---")
print("Title:", driver.title)

driver.quit()