import time
import pytest
from playwright.sync_api import Page
from faker import Faker
import allure
fake = Faker("ru_RU")

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True
    }

@allure.step("Открытие главной страницы")
def open_page(page: Page):
    target_url = "https://103.137.248.13:8443/".strip()
    page.goto(target_url, timeout=60000)

@allure.step("Переход на страницу регистрации ученика")
def registration(active_page: Page):
    active_page.locator("a[href='/register'].h-14").click()

@allure.step("Заполнение формы регистрации ученика")
def fill_student_form(active_page: Page):
    password = "12345"
    active_page.locator("#last-name").fill(fake.last_name())
    active_page.locator("#first-name").fill(fake.first_name())
    active_page.locator("#patronymic").fill(fake.middle_name())
    active_page.locator("#email").fill(fake.email())
    active_page.locator("#register-login").fill(fake.user_name())
    active_page.locator("#register-password").fill(password)
    active_page.locator("#confirm-password").fill(password)
    active_page.get_by_role("button", name="Продолжить", exact=True).click()
    active_page.get_by_role("button", name="Завершить регистрацию", exact=True).click()
    time.sleep(3)

@allure.title("Тест регистрации ученика")
def test_student_reg(page: Page):
    open_page(page)
    registration(page)
    fill_student_form(page)
