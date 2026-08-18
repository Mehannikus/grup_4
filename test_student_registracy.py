import time
import pytest
from playwright.sync_api import Page
from faker import Faker


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True  # Жестко прописываем игнорирование SSL-ошибок в коде
    }
# 1. ШАГ ОТКРЫТИЯ СТРАНИЦЫ
# Убрали префикс test_, чтобы pytest не запускал эту функцию как отдельный тест
def open_student(page: Page):
    print("Открываем страницу сайта...")
    # Так как у вас в консоли была ошибка 'Timeout 30000ms exceeded',
    # увеличим время ожидания загрузки сайта до 60 секунд (60000)
    target_url = "https://103.137.248.13:8443".strip()
    page.goto(target_url, timeout=60000)
    
def student_registration(active_page: Page):
    active_page.locator("a[href='/register'].h-14").click()
    
def fill_student_form(page: Page):
    fake = Faker("ru_RU")
    print("Заполняем поля регистрации студента...")
    password = "12345"
    page.locator("#last-name").fill(fake.last_name())
    page.locator("#first-name").fill(fake.first_name())
    page.locator("#patronymic").fill(fake.middle_name())
    page.locator("#email").fill(fake.email())
    page.locator("#register-login").fill(fake.last_name())
    page.locator("#register-password").fill(password)
    page.locator("#confirm-password").fill(password)
    page.get_by_role("button", name="Продолжить", exact=True).click()
    page.get_by_role("button", name="Завершить регистрацию", exact=True).click()
    time.sleep(2)  # Пауза, чтобы успеть увидеть заполненные поля


def test_main(page: Page):
    # Шаг А: Открываем сайт
    open_student(page)

    # Шаг Б: Заполняем форму
    student_registration(page)
    fill_student_form(page)
    