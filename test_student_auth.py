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

@allure.step("Переход на форму авторизации ученика")
def login(active_page: Page):
    active_page.locator(r"a[href='/login'].bg-white\/78").click()

@allure.step("Заполнение формы авторизации ученика")
def fill_auth_form(active_page: Page):
    active_page.locator("#login").fill("OlegDV")
    active_page.locator("input[name='password']").fill("DOV23580")
    active_page.locator("button[type='submit']").click()
    time.sleep(2)

@allure.title("Тест авторизации ученика")
def test_stud_auth(page: Page):
    open_page(page)
    login(page)
    fill_auth_form(page)
