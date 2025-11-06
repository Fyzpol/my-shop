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
# login_email_field = driver.find_element(By.ID, ("username"))
# login_email_field.send_keys("fyzpol@gmail.com")
# login_password =driver.find_element(By.ID, ("password"))
# login_password.send_keys("F1234567890!@")
#
# login_btn = driver.find_element(By.CSS_SELECTOR, "input.woocommerce-Button.button[value='Login']")
# time.sleep(5)
# login_btn.click()
# shop_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Shop')]")))
# time.sleep(2)
# shop_btn.click()
# book_element = wait.until(EC.element_to_be_clickable((By.XPATH, "//h3[text()='HTML5 Forms']")))
# book_element.click()
#
# product_title = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".product_title.entry-title")))
# assert "HTML5 Forms" in product_title.text
# print("Successfully opened HTML5 Forms book page")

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
# login_email_field = driver.find_element(By.ID, ("username"))
# login_email_field.send_keys("fyzpol@gmail.com")
# login_password =driver.find_element(By.ID, ("password"))
# login_password.send_keys("F1234567890!@")
#
# login_btn = driver.find_element(By.CSS_SELECTOR, "input.woocommerce-Button.button[value='Login']")
# time.sleep(5)
# login_btn.click()
# shop_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Shop')]")))
# time.sleep(5)
# shop_btn.click()
# html_element = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'HTML')]")))
# html_element.click()
#
# products = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.product")))
# actual_count = len(products)
# expected_count = 3
#
# print(f"✓ Найдено товаров: {actual_count}")
#
# if actual_count == expected_count:
#     print("ТЕСТ ПРОЙДЕН: Отображается три товара")
# else:
#     print(f"ТЕСТ НЕ ПРОЙДЕН: Ожидалось {expected_count} товаров, но найдено {actual_count}")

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
# login_email_field = driver.find_element(By.ID, "username")  # Убрал лишние скобки
# login_email_field.send_keys("fyzpol@gmail.com")
# login_password = driver.find_element(By.ID, "password")  # Убрал лишние скобки
# login_password.send_keys("F1234567890!@")
#
# login_btn = driver.find_element(By.CSS_SELECTOR, "input.woocommerce-Button.button[value='Login']")
# time.sleep(2)
# login_btn.click()
#
# shop_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Shop')]")))
# time.sleep(2)
# shop_btn.click()
#
#
# element_sort = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "orderby")))
# select = Select(element_sort)
#
# selected_option = driver.find_element(By.XPATH, "//select[@name='orderby']/option[@selected]")
# selected_value = selected_option.get_attribute("value")
# print(f"✓ Текущая сортировка: {selected_value}")
#
# select.select_by_value("price-desc")
# print("Применена сортировка по убыванию цены")
#
# time.sleep(3)
#
# element_sort_updated = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "orderby")))
# select_updated = Select(element_sort_updated)  # Создаем НОВЫЙ объект Select
#
# updated_selected = driver.find_element(By.XPATH, "//select[@name='orderby']/option[@selected]")
# updated_value = updated_selected.get_attribute("value")
# print(f"✓ Новая сортировка: {updated_value}")
#
#
# assert updated_value == "price-desc", f"Ожидалось 'price-desc', но получено '{updated_value}'"
# print("ТЕСТ ПРОЙДЕН: Сортировка по цене от большей к меньшей установлена")


# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import Select
# import time
#
# driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
# driver.get("https://practice.automationtesting.in")
# driver.maximize_window
# wait = WebDriverWait(driver, 15)
#
# my_account = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'My Account')]")))
# my_account.click()
# login_email_field = driver.find_element(By.ID, "username")  # Убрал лишние скобки
# login_email_field.send_keys("fyzpol@gmail.com")
# login_password = driver.find_element(By.ID, "password")  # Убрал лишние скобки
# login_password.send_keys("F1234567890!@")
#
# login_btn = driver.find_element(By.CSS_SELECTOR, "input.woocommerce-Button.button[value='Login']")
# time.sleep(2)
# login_btn.click()
#
# shop_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Shop')]")))
# time.sleep(2)
# shop_btn.click()
#
# android_book = wait.until(EC.element_to_be_clickable((By.XPATH, "//h3[contains(text(), 'Android Quick Start Guide')]")))
# android_book.click()
# time.sleep(3)
#
# old_price = wait.until(EC.visibility_of_element_located((By.XPATH, "//del//span[@class='woocommerce-Price-amount amount']")))
# assert old_price.text == "₹600.00"
# print("Старая цена: ₹600.00")
#
#
# new_price = driver.find_element(By.XPATH, "//ins//span[@class='woocommerce-Price-amount amount']")
# assert new_price.text == "₹450.00"
# print("Новая цена: ₹450.00")
#
# book_image = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "img[title='Android Quick Start Guide']")))
# book_image.click()
# print("Обложка книги нажата")
# time.sleep(3)
#
# close_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "pp_close")))
# close_btn.click()
# print("Превью закрыто")
#
# print("Все задачи выполнены успешно!")

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import Select
# import time
#
# driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
# driver.get("https://practice.automationtesting.in")
# driver.maximize_window
# wait = WebDriverWait(driver, 15)
#
# shop_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Shop')]")))
# time.sleep(2)
# shop_btn.click()
# print("Переход в магазин выполнен")
# time.sleep(2)
#
# html5_book = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='html5-webapp'] h3")))
#
# driver.execute_script("arguments[0].scrollIntoView();", html5_book)
# time.sleep(1)
#
# book_container = html5_book.find_element(By.XPATH, "./ancestor::li[contains(@class, 'product')]")
# add_to_cart_btn = book_container.find_element(By.CSS_SELECTOR, "a.add_to_cart_button")
# add_to_cart_btn.click()
# print("Книга 'HTML5 WebApp Development' добавлена в корзину")
#
# time.sleep(3)
#
# cart_contents = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[contains(@class, 'cart-contents')]")))
# cart_text = cart_contents.text
# print(f"Текст корзины: '{cart_text}'")
#
#
# assert "1 Item" in cart_text, f"Ожидалось '1 Item' в тексте корзины, но получено: '{cart_text}'"
# print("Количество товаров: 1 Item")
#
# assert "₹180.00" in cart_text, f"Ожидалось '₹180.00' в тексте корзины, но получено: '{cart_text}'"
# print("Стоимость: ₹180.00")
#
#
# cart_contents.click()
# print("Переход в корзину выполнен")
#
# subtotal = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "tr.cart-subtotal .woocommerce-Price-amount.amount")))
# subtotal_text = subtotal.text
# print(f"Subtotal: {subtotal_text}")
#
# assert subtotal_text == "₹180.00", f"Ожидалось '₹180.00' в Subtotal, но получено: '{subtotal_text}'"
# print("Subtotal проверен")
#
# total = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "tr.order-total .woocommerce-Price-amount.amount")))
# total_text = total.text
# print(f"✓ Total: {total_text}")
#
# assert total_text == "₹183.60", f"Ожидалось '₹189.00' в Total, но получено: '{total_text}'"
# print("Total проверен")
# print("Все тесты пройдены успешно!")
#
# time.sleep(2)
# driver.quit()

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import Select
# import time
#
# driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
# driver.get("https://practice.automationtesting.in")
# driver.maximize_window
# wait = WebDriverWait(driver, 15)
# shop_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Shop')]")))
# time.sleep(2)
# shop_btn.click()
# print("Переход в магазин выполнен")
# time.sleep(2)
#
# driver.execute_script("window.scrollBy(0, 300);")
# html5_app_dev_book = driver.find_element(By.CSS_SELECTOR, "a[data-product_id='182']")
# html5_app_dev_book.click()
# time.sleep(2)
# js_date_book = driver.find_element(By.CSS_SELECTOR, "a[data-product_id='180']")
# js_date_book.click()
# time.sleep(2)
# cart_content = driver.find_element(By.CLASS_NAME, "wpmenucart-contents")
# cart_content.click()
# remove_item_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "(//a[@class='remove'])[1]")))
# remove_item_btn.click()
#
# undo_remove_book = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Undo?")))
# undo_remove_book.click()
#
# quantity_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@title='Qty']")))
# quantity_field.clear()
# quantity_field.send_keys("3")
#
# update_btn = wait.until(EC.element_to_be_clickable((By.NAME, "update_cart")))
# update_btn.click()
#
# time.sleep(2)
# updated_quantity = driver.find_element(By.XPATH, "//input[@title='Qty']")
# assert updated_quantity.get_attribute("value") == "3", "Количество не равно 3"
# print("Количество товара равно 3")
#
# time.sleep(2)
#
# coupon_btn = wait.until(EC.element_to_be_clickable((By.NAME, "apply_coupon")))
# coupon_btn.click()
#
# error_message = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "woocommerce-error")))
# assert "Please enter a coupon code." in error_message.text
# print("Сообщение 'Please enter a coupon code.' появилось")
#
# time.sleep(2)
# driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.get("https://practice.automationtesting.in")
driver.maximize_window
wait = WebDriverWait(driver, 15)

shop_btn = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Shop")))
shop_btn.click()
print("Переход в магазин выполнен")

driver.execute_script("window.scrollBy(0, 300);")
time.sleep(2)

html5_book = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@data-product_id='182' and contains(@class, 'add_to_cart_button')]")))
html5_book.click()
time.sleep(2)

cart_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "wpmenucart-contents")))
cart_btn.click()
time.sleep(2)

checkout_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "checkout-button")))
checkout_btn.click()
time.sleep(2)

first_name = wait.until(EC.element_to_be_clickable((By.ID, "billing_first_name")))
first_name.send_keys("Ann")

last_name = driver.find_element(By.ID, "billing_last_name")
last_name.send_keys("Pol")

email = driver.find_element(By.ID, "billing_email")
email.send_keys("ann.pol@example.com")

phone = driver.find_element(By.ID, "billing_phone")
phone.send_keys("1234567890")

country_dropdown = driver.find_element(By.ID, "s2id_billing_country")
country_dropdown.click()

country_search = driver.find_element(By.ID, "s2id_autogen1_search")
country_search.send_keys("Russia")

country_option = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "select2-match")))
country_option.click()

address = driver.find_element(By.ID, "billing_address_1")
address.send_keys("123 Morskaya Street")

city = driver.find_element(By.ID, "billing_city")
city.send_keys("Alushta")

state = driver.find_element(By.ID, "billing_state")
state.send_keys("CR")

postcode = driver.find_element(By.ID, "billing_postcode")
postcode.send_keys("19504")

driver.execute_script("window.scrollBy(0, 600);")
time.sleep(2)

check_payments = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='cheque']")))
check_payments.click()

place_order_btn = wait.until(EC.element_to_be_clickable((By.ID, "place_order")))
place_order_btn.click()

thank_you_message = wait.until(EC.visibility_of_element_located((By.XPATH, "//p[contains(text(), 'Thank you. Your order has been received.')]")))
assert "Thank you. Your order has been received." in thank_you_message.text
print("Надпись 'Thank you. Your order has been received.' отображается")

payment_method = wait.until( EC.visibility_of_element_located((By.XPATH, "//td[contains(text(), 'Check Payments')]")))
assert "Check Payments" in payment_method.text
print("Payment Method: Check Payments отображается")
print("Все тесты пройдены успешно!")

time.sleep(3)
driver.quit()