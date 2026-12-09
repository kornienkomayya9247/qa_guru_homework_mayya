import time
from selenium import webdriver
from selenium.webdriver.common.by import By


# ТЕСТ 1. Позитивный: правильные данные

print("--- ТЕСТ 1: Позитивный (все поля) ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    driver.maximize_window()
    time.sleep(2)

    driver.find_element(By.ID, "userName").send_keys("Иван Иванов")
    driver.find_element(By.ID, "userEmail").send_keys("ivan@example.com")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    result_box = driver.find_element(By.ID, "output")
    assert "Иван Иванов" in result_box.text
    assert "ivan@example.com" in result_box.text
    print("Успешно: данные отправлены.")
finally:
    driver.quit()


# ТЕСТ 2. Негативный: Email без собачки

print("--- ТЕСТ 2: Негативный (Email без @) ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    driver.maximize_window()
    time.sleep(2)

    driver.find_element(By.ID, "userName").send_keys("Петр Петров")
    driver.find_element(By.ID, "userEmail").send_keys("petr_example.com")  # Ошибка
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    result_box = driver.find_element(By.ID, "output")
    # Проверяем, что неправильного email НЕТ в выводе
    assert "petr_example.com" not in result_box.text
    print("Успешно: неверный Email отклонен.")
finally:
    driver.quit()


# ТЕСТ 3. Негативный: Пустой Email

print("--- ТЕСТ 3: Негативный (Пустой Email) ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    driver.maximize_window()
    time.sleep(2)

    driver.find_element(By.ID, "userName").send_keys("Сергей Сергеев")
    # Email оставляем пустым
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    result_box = driver.find_element(By.ID, "output")
    # Сайт выводит имя, но email остается пустым. Проверяем, что сайт не упал.
    assert "Сергей Сергеев" in result_box.text
    print("Успешно: форма обработала пустой Email.")
finally:
    driver.quit()


# ТЕСТ 4. Негативный: Спецсимволы в Email

print("--- ТЕСТ 4: Негативный (Спецсимволы) ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    driver.maximize_window()
    time.sleep(2)

    driver.find_element(By.ID, "userName").send_keys("Анна Аннова")
    driver.find_element(By.ID, "userEmail").send_keys("anna@!#$%^&*().com")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    result_box = driver.find_element(By.ID, "output")
    assert "anna@!#$%^&*().com" not in result_box.text
    print("Успешно: спецсимволы в Email отклонены.")
finally:
    driver.quit()


# ТЕСТ 5. Безопасность: SQL-инъекция в Name

print("--- ТЕСТ 5: Безопасность (SQL-инъекция) ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    driver.maximize_window()
    time.sleep(2)

    driver.find_element(By.ID, "userName").send_keys("'; DROP TABLE users; --")
    driver.find_element(By.ID, "userEmail").send_keys("sql@example.com")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    result_box = driver.find_element(By.ID, "output")
    # Главное, что сайт не упал с ошибкой 500 и не сломался (блок существует)
    assert result_box is not None
    print("Успешно: сайт безопасно обработал SQL-инъекцию.")
finally:
    driver.quit()


# ТЕСТ 6. Current Address и Permanent Address

print("--- ТЕСТ 6: Адреса (Current & Permanent) ---")
driver = webdriver.Chrome()
try:
    driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    driver.maximize_window()
    time.sleep(2)

    driver.find_element(By.ID, "userName").send_keys("Мария Иванова")
    driver.find_element(By.ID, "userEmail").send_keys("maria@example.com")
    driver.find_element(By.ID, "currentAddress").send_keys("г. Казань, ул. Баумана, 10")
    driver.find_element(By.ID, "permanentAddress").send_keys("г. Москва, ул. Тверская, 5")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    result_box = driver.find_element(By.ID, "output")

    # Проверяем, что адреса появились именно в своих полях
    assert "г. Москва, ул. Митинская, 10" in result_box.find_element(By.ID, "currentAddress").text
    assert "г. Москва, ул. Тверская, 10" in result_box.find_element(By.ID, "permanentAddress").text
    print("Успешно: поля адресов работают корректно.")
finally:
    driver.quit()

print("\nВсе тесты завершены!")