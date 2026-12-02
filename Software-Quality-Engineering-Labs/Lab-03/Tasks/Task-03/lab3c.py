from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

male = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
female = driver.find_element(By.XPATH, "//label[@for='gender-radio-2']")

male.click()

male_selected = driver.find_element(By.ID, "gender-radio-1").is_selected()
print("Male Selected:", male_selected)

female.click()

female_selected = driver.find_element(By.ID, "gender-radio-2").is_selected()
male_selected = driver.find_element(By.ID, "gender-radio-1").is_selected()

print("Male Selected:", male_selected)
print("Female Selected:", female_selected)

if female_selected and not male_selected:
    print("Test Passed: Only one radio button is selected")
else:
    print("Test Failed: Radio button selection is incorrect")

driver.quit()
