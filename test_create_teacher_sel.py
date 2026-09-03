import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from faker import Faker


@pytest.fixture(scope="session")
def browser_driver():
    """Создает и настраивает драйвер браузера Chrome."""
    chrome_options = Options()
    chrome_options.add_argument("--ignore-certificate-errors")
    chrome_options.add_argument("--allow-insecure-localhost")

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    yield driver
    driver.quit()


@pytest.fixture
def page(browser_driver):
    """Фикстура для передачи драйвера в тесты."""
    return browser_driver


# --- БЕЗОПАСНЫЕ ФУНКЦИИ С TRY-EXCEPT ---

def safe_click(driver: webdriver.Chrome, locator: tuple[str, str], timeout: int = 10):
    """Безопасно кликает по элементу с обработкой исключения таймаута."""
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
    except TimeoutException:
        pytest.fail(f"Не удалось кликнуть по элементу {locator} за {timeout} сек. Элемент не стал кликабельным.")


def safe_send_keys(driver: webdriver.Chrome, locator: tuple[str, str], text: str, timeout: int = 10):
    """Безопасно вводит текст в поле с очисткой и обработкой исключения таймаута."""
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(text)
    except TimeoutException:
        pytest.fail(f"Не удалось ввести текст в элемент {locator} за {timeout} сек. Элемент не появился на странице.")


# --- ОСНОВНЫЕ ФУНКЦИИ ТЕСТА ---

def open_admin_page(page: webdriver.Chrome):
    """Открывает страницу авторизации админа по полному URL."""
    target_url = "https://103.137.248.13:8443/admin/login".strip()
    page.get(target_url)


def fill_auth_form(active_page: webdriver.Chrome):
    """Заполняет форму авторизации."""
    safe_send_keys(active_page, (By.CSS_SELECTOR, "#admin-login"), "admin")
    safe_send_keys(active_page, (By.CSS_SELECTOR, "#admin-password"), "admin123")
    safe_click(active_page, (By.CSS_SELECTOR, "button[type='submit']"))


def navigate_to_teachers(active_page: webdriver.Chrome):
    """Переходит в раздел учителей."""
    safe_click(active_page, (By.CSS_SELECTOR, "a[href='/admin/teachers']"))


def click_create_button(active_page: webdriver.Chrome):
    """Кликает по кнопке создания нового учителя."""
    safe_click(active_page, (By.XPATH, "//button[text()='Создать']"))


def create_form(active_page: webdriver.Chrome):
    """Заполняет форму создания учителя фейковыми данными."""
    fake = Faker("ru_RU")
    safe_send_keys(active_page, (By.CSS_SELECTOR, "#new-teacher-last-name"), fake.last_name())
    safe_send_keys(active_page, (By.CSS_SELECTOR, "#new-teacher-first-name"), fake.first_name())
    safe_send_keys(active_page, (By.CSS_SELECTOR, "#new-teacher-patronymic"), fake.middle_name())
    safe_send_keys(active_page, (By.CSS_SELECTOR, "#new-teacher-login"), fake.user_name())
    safe_send_keys(active_page, (By.CSS_SELECTOR, "#new-teacher-password"), fake.password())
    # time.sleep(5)
    safe_click(active_page, (By.XPATH, "//button[text()='Создать учителя']"))


def test_admin_login_flow(page: webdriver.Chrome):
    """Основной сценарий автотеста."""
    open_admin_page(page)
    fill_auth_form(page)
    navigate_to_teachers(page)
    click_create_button(page)
    create_form(page)

