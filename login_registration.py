# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import Select
# import time
#
# driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
# driver.implicitly_wait(10)
# driver.get("https://practice.automationtesting.in")
# wait = WebDriverWait(driver, 15)
#
# my_account = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'My Account')]")))
# my_account.click()
# register_email_field = driver.find_element(By.ID, ("reg_email"))
# register_email_field.send_keys("fyzpol@gmail.com")
# register_password =driver.find_element(By.ID, ("reg_password"))
# register_password.send_keys("F1234567890!@")
#
# register_btn = driver.find_element(By.CSS_SELECTOR, "input.woocommerce-Button.button[name='register']")
# time.sleep(5)
# register_btn.click()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.implicitly_wait(10)
driver.get("https://practice.automationtesting.in")
wait = WebDriverWait(driver, 15)

my_account = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'My Account')]")))
my_account.click()
login_email_field = driver.find_element(By.ID, ("username"))
login_email_field.send_keys("fyzpol@gmail.com")
login_password =driver.find_element(By.ID, ("password"))
login_password.send_keys("F1234567890!@")

login_btn = driver.find_element(By.CSS_SELECTOR, "input.woocommerce-Button.button[value='Login']")
time.sleep(5)
login_btn.click()
logout_btn = driver.find_element(By.PARTIAL_LINK_TEXT, 'Logout')
if logout_btn.is_enabled():
    print ('logout существует')
else:
    print ('logout не существует')