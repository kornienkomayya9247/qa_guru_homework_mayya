import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# Общие настройки для всех тестов
URL_TEXT_BOX = "https://qa-guru.github.io/one-page-form/text-box.html"
URL_LOGIN = "https://qa-guru.github.io/one-page-form/login.html"
URL_REG_FORM = "https://qa-guru.github.io/one-page-form/automation-practice-form.html"


def init_driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(5)  # Неявное ожидание (Implicit Wait)
    return driver



# ЧАСТЬ 1. Text Box Form (новые знания: Waits + JS)

print("--- ЧАСТЬ 1: Text Box Form ---")
driver = init_driver()
try:
    driver.get(URL_TEXT_BOX)
    wait = WebDriverWait(driver, 10)  # Явное ожидание (Explicit Wait)

    # Ждем, пока поле станет кликабельным
    name_field = wait.until(EC.element_to_be_clickable((By.ID, "userName")))
    name_field.clear()
    name_field.send_keys("Анна Каренина")

    email_field = driver.find_element(By.ID, "userEmail")
    email_field.clear()
    email_field.send_keys("anna@example.com")

    # Клик через JS (на случай, если что-то перекрывает)
    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].click();", submit_btn)

    # Ждем появления результата
    result_box = wait.until(EC.visibility_of_element_located((By.ID, "output")))
    assert "Анна Каренина" in result_box.text
    print("Text Box: Позитивный тест с Explicit Wait пройден.")
finally:
    driver.quit()


# ЧАСТЬ 2. Login Form (негативный тест с ожиданием ошибки)

print("--- ЧАСТЬ 2: Login Form ---")
driver = init_driver()
try:
    driver.get(URL_LOGIN)
    wait = WebDriverWait(driver, 10)

    login_field = wait.until(EC.element_to_be_clickable((By.ID, "login-input")))
    login_field.send_keys("admin")

    password_field = driver.find_element(By.ID, "password-input")
    password_field.send_keys("wrongpassword")

    driver.find_element(By.ID, "submit-button").click()

    # Ждем появления сообщения об ошибке
    error_msg = wait.until(EC.visibility_of_element_located((By.ID, "error-message")))
    assert "Wrong login or password" in error_msg.text
    print("Login Form: Негативный тест пройден.")
finally:
    driver.quit()


# ЧАСТЬ 3. Student Registration Form (сложные элементы)

print("--- ЧАСТЬ 3: Student Registration Form ---")
driver = init_driver()
try:
    driver.get(URL_REG_FORM)
    wait = WebDriverWait(driver, 10)

    # 1. Закрываем рекламный баннер, если он есть (динамический контент)
    try:
        banner_close = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='fixedban']/div/div/button")))
        banner_close.click()
        # Ждем, пока баннер исчезнет
        wait.until(EC.invisibility_of_element(banner_close))
    except:
        print("Баннер не появился, продолжаем.")

    # 2. Заполняем имя и фамилию
    wait.until(EC.element_to_be_clickable((By.ID, "firstName"))).send_keys("Петр")
    driver.find_element(By.ID, "lastName").send_keys("Петров")
    driver.find_element(By.ID, "userEmail").send_keys("petr@example.com")

    # 3. Радиокнопка (кликаем по label, т.к. сам input скрыт)
    driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()

    # 4. Телефон
    driver.find_element(By.ID, "userNumber").send_keys("9998887766")

    # 5. Календарь (Date of Birth)
    date_input = driver.find_element(By.ID, "dateOfBirthInput")
    date_input.click()
    # Ждем открытия календаря
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "react-datepicker__month-container")))
    # Выбираем месяц (например, Ноябрь - 11)
    driver.find_element(By.CLASS_NAME, "react-datepicker__month-select").click()
    driver.find_element(By.XPATH, "//option[@value='10']").click()  # 10 = Ноябрь (с 0)
    # Выбираем год (1990)
    driver.find_element(By.CLASS_NAME, "react-datepicker__year-select").click()
    driver.find_element(By.XPATH, "//option[@value='1990']").click()
    # Выбираем день (15)
    driver.find_element(By.CSS_SELECTOR,
                        ".react-datepicker__day--015:not(.react-datepicker__day--outside-month)").click()

    # 6. Subjects (автодополнение)
    subjects_input = driver.find_element(By.ID, "subjectsInput")
    subjects_input.send_keys("Maths")
    subjects_input.send_keys(Keys.ENTER)

    # 7. Чекбоксы (Hobbies)
    driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']").click()

    # 8. Загрузка файла
    temp_file = os.path.abspath("test_upload.txt")
    with open(temp_file, "w") as f:
        f.write("test data")
    driver.find_element(By.ID, "uploadPicture").send_keys(temp_file)

    # 9. Адрес
    driver.find_element(By.ID, "currentAddress").send_keys("г. Москва, ул. Тверская, 1")

    # 10. Скролл вниз через JS, чтобы увидеть дропдауны
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    # 11. Выпадающий список State
    driver.find_element(By.ID, "state").click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//div[text()='NCR']"))).click()

    # 12. Выпадающий список City
    driver.find_element(By.ID, "city").click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//div[text()='Delhi']"))).click()

    # 13. Клик Submit через JS (на случай перекрытий)
    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].click();", submit_btn)

    # 14. Проверка модального окна с результатом
    modal_title = wait.until(EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg")))
    assert "Thanks for submitting the form" in modal_title.text
    print("Student Registration Form: Успешно заполнена и отправлена!")

    # Удаляем временный файл
    if os.path.exists(temp_file):
        os.remove(temp_file)

finally:
    driver.quit()

print("\nВсе тесты из ДЗ №3 завершены!")