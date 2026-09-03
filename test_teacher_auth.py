import time
import pytest
from playwright.sync_api import Page
import allure

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True
    }

@allure.step("Открытие главной страницы")
def open_page(page: Page):
    target_url = "https://103.137.248.13:8443".strip()
    page.goto(target_url, timeout=60000)

@allure.step("Переход на форму авторизации учителя")
def login(active_page: Page):
    active_page.locator(r"a[href='/login'].bg-white\/78").click()
    active_page.get_by_role("button", name=" Я учитель ", exact=True).click()
    time.sleep(3)

@allure.step("Заполнение формы авторизации учителя")
def fill_auth_form(active_page: Page):
    active_page.locator("#login").fill("kolis")
    active_page.locator("input[name='password']").fill("kol23580")
    active_page.locator("button[type='submit']").click()
    time.sleep(5)

@allure.title("Тест авторизации учителя")
def test_teach_auth(page: Page):
    open_page(page)
    login(page)
    fill_auth_form(page)