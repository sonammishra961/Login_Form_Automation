from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.implicitly_wait(10)

driver.get("https://the-internet.herokuapp.com/login")
driver.maximize_window()

driver.find_element(By.ID, "username").send_keys("tomsmith")

driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

message = driver.find_element(By.ID, "flash").text

if "You logged into a secure area!" in message:
    print("Login Test Passed")
else:
    print("Login Test Failed")

driver.quit()
