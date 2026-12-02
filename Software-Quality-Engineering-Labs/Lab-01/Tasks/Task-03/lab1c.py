from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")
time.sleep(2) 


title_before = driver.title
print("Title before refresh:", title_before)


driver.refresh()
time.sleep(2) 

title_after = driver.title
print("Title after refresh:", title_after)

driver.quit()