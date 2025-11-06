from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.implicitly_wait(10)
driver.get("https://practice.automationtesting.in")
wait = WebDriverWait(driver, 15)

driver.execute_script("window.scrollTo(0, 600);")
time.sleep(2)

 # 3. Нажать на название книги "Selenium Ruby"
book_title = wait.until(EC.element_to_be_clickable((By.XPATH, "//h3[contains(text(), 'Selenium Ruby')]")))
book_title.click()

# 4. Нажать на вкладку "REVIEWS"
reviews_tab = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Reviews')]")))
reviews_tab.click()

time.sleep(2)

# 5. Поставить 5 звёзд
five_stars = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "star-5")))
five_stars.click()

# 6. Заполнить поле "Review"
review_textarea = wait.until(EC.element_to_be_clickable((By.ID, "comment")))
review_textarea.send_keys("Nice book!")

# 7. Заполнить поле "Name"
name_field = driver.find_element(By.ID, "author")
name_field.send_keys("Anna")

# 8. Заполнить "Email"
email_field = driver.find_element(By.ID, "email")
email_field.send_keys("fyzpol@gmail.com")

# 9. Нажать на кнопку "SUBMIT"
submit_btn = driver.find_element(By.ID, "submit")
submit_btn.click()
time.sleep(3)
print("Тест успешно выполнен! Отзыв отправлен.")
driver.quit()