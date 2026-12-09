import time
from selenium import webdriver
from selenium.webdriver.common.by import By


# ТЕСТ 1. Позитивный: правильные логин и пароль

print("--- ТЕСТ 1: Позитивный вход ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/login.html")
    driver.maximize_window()
    time.sleep(2)

    # Заполняем поля
    driver.find_element(By.ID, "login-input").send_keys("user1")
    driver.find_element(By.ID, "password-input").send_keys("password1")
    driver.find_element(By.ID, "submit-button").click()
    time.sleep(2)

    # Проверяем, что появилось приветственное сообщение
    welcome_message = driver.find_element(By.ID, "welcome-message").text
    assert "Welcome, user1!" in welcome_message
    print("Успешно: вход выполнен.")
finally:
    driver.quit()



# ТЕСТ 2. Негативный: Неверный пароль

print("--- ТЕСТ 2: Неверный пароль ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/login.html")
    driver.maximize_window()
    time.sleep(2)

    driver.find_element(By.ID, "login-input").send_keys("user1")
    driver.find_element(By.ID, "password-input").send_keys("wrong_password")
    driver.find_element(By.ID, "submit-button").click()
    time.sleep(2)

    error_message = driver.find_element(By.ID, "error-message").text
    assert "Wrong login or password" in error_message
    print("Успешно: неверный пароль отклонен.")
finally:
    driver.quit()



# ТЕСТ 3. Негативный: Пустые поля

print("--- ТЕСТ 3: Пустые поля ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/login.html")
    driver.maximize_window()
    time.sleep(2)

    # Просто нажимаем кнопку, ничего не вводя
    driver.find_element(By.ID, "submit-button").click()
    time.sleep(2)

    error_message = driver.find_element(By.ID, "error-message").text
    # Проверяем, что сайт требует заполнить поля
    assert "Login and password are required" in error_message
    print("Успешно: пустые поля отклонены.")
finally:
    driver.quit()



# ТЕСТ 4. Негативный: SQL-инъекция в поле логина

print("--- ТЕСТ 4: SQL-инъекция (безопасность) ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/login.html")
    driver.maximize_window()
    time.sleep(2)

    # Пытаемся "взломать" базу данных через логин
    driver.find_element(By.ID, "login-input").send_keys("' OR 1=1 --")
    driver.find_element(By.ID, "password-input").send_keys("any_password")
    driver.find_element(By.ID, "submit-button").click()
    time.sleep(2)

    # Если появилось сообщение об ошибке, значит защита сработала (сайт не пустил хакера)
    error_message = driver.find_element(By.ID, "error-message").text
    assert "Wrong login or password" in error_message
    print("Успешно: SQL-инъекция безопасно обработана.")
finally:
    driver.quit()



# ТЕСТ 5. Негативный: Слишком короткие данные

print("--- ТЕСТ 5: Слишком короткие данные ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/login.html")
    driver.maximize_window()
    time.sleep(2)

    driver.find_element(By.ID, "login-input").send_keys("ab") # Меньше 3 символов
    driver.find_element(By.ID, "password-input").send_keys("123") # Меньше 6 символов
    driver.find_element(By.ID, "submit-button").click()
    time.sleep(2)

    # Проверяем, что мы НЕ попали в личный кабинет (приветствия нет)
    # На странице логина обычно есть поле ввода, значит, мы остались на месте
    assert driver.find_elements(By.ID, "welcome-message") == [] or not driver.find_element(By.ID, "welcome-message").is_displayed()
    print("Успешно: слишком короткие данные не пропущены в систему.")
finally:
    driver.quit()


print("\nВсе тесты завершены!")
