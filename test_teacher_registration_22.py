import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from faker import Faker

# Фикстура для инициализации драйвера
@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    # Игнорируем ошибки HTTPS (аналог ignore_https_errors в Playwright)
    options.accept_insecure_certs = True 
    
    # Опционально: запуск в headless режиме (без открытия окна браузера)
    # options.add_argument("--headless") 
    
    driver = webdriver.Chrome(options=options)
    # Неявное ожидание как запасной вариант
    driver.implicitly_wait(5) 
    yield driver
    driver.quit()


def test_admin_login_flow(driver):
    # Создаем объект ожидания с таймаутом 60 секунд (как в оригинале)
    wait = WebDriverWait(driver, 60)
    fake = Faker("ru_RU")
    
    try:
        # 1. Открываем страницу админки
        print("Открываем страницу авторизации...")
        driver.get("https://103.137.248.13:8443/admin/login")

        # 2. Заполняем форму авторизации
        print("Заполняем поля авторизации...")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#admin-login"))).send_keys("admin")
        driver.find_element(By.CSS_SELECTOR, "#admin-password").send_keys("admin123")
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

        # 3. Переходим в раздел 'Учителя'
        print("Переходим в раздел 'Учителя'...")
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/admin/teachers']"))).click()

        # 4. Нажимаем кнопку 'Создать'
        # В Selenium нет прямого аналога get_by_role, поэтому используем точный XPath
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Создать']"))).click()

        # 5. Заполняем форму создания учителя
        print("Заполняем данные нового учителя...")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#new-teacher-last-name"))).send_keys(fake.last_name())
        driver.find_element(By.CSS_SELECTOR, "#new-teacher-first-name").send_keys(fake.first_name())
        driver.find_element(By.CSS_SELECTOR, "#new-teacher-patronymic").send_keys(fake.middle_name())
        driver.find_element(By.CSS_SELECTOR, "#new-teacher-login").send_keys(fake.last_name())
        driver.find_element(By.CSS_SELECTOR, "#new-teacher-password").send_keys(fake.password())

        # Нажимаем кнопку 'Создать учителя'
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Создать учителя']"))).click()
        
        print("Тест успешно завершен!")

    # --- Блок обработки исключений ---
    except TimeoutException as e:
        # Сохраняем скриншот при таймауте для отладки
        driver.save_screenshot("timeout_error.png")
        pytest.fail(f"Превышено время ожидания элемента (TimeoutException): {e}")
        
    except NoSuchElementException as e:
        driver.save_screenshot("no_such_element_error.png")
        pytest.fail(f"Элемент не найден на странице (NoSuchElementException): {e}")
        
    except ElementClickInterceptedException as e:
        driver.save_screenshot("click_intercepted_error.png")
        pytest.fail(f"Клик по элементу перехвачен другим элементом (ElementClickInterceptedException): {e}")
        
    except Exception as e:
        driver.save_screenshot("unexpected_error.png")
        pytest.fail(f"Произошла непредвиденная ошибка: {e}")
        