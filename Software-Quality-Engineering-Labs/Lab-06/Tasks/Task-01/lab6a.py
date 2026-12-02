from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()


driver.get("https://www.google.com")
driver.save_screenshot("google.png")
print("Google screenshot saved")

driver.get("https://www.wikipedia.org")
driver.save_screenshot("wikipedia.png")
print("Wikipedia screenshot saved")

driver.get("https://www.python.org")
driver.save_screenshot("python.png")
print("Python screenshot saved")

driver.quit()
