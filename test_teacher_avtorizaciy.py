import time
import pytest
from playwright.sync_api import Page

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True
    }

def open_admin_page(page: Page):
    print("Открываем страницу сайта...")

    target_url = "https://103.137.248.13:8443".strip()
    page.goto(target_url, timeout=60000)

def fill_auth_form(active_page: Page):
    print("Заполняем поля авторизации...")
    active_page.locator(r"a[href='/login'].bg-white\/78").click()
    active_page.get_by_role("button", name="Я учитель", exact=True).click()
    active_page.locator("#login").fill("1234")
    active_page.locator("input[name='password']").fill("1234")
    active_page.locator("button[type='submit']").click()
    
    time.sleep(5)

 
def test_admin_login_flow(page: Page):
    open_admin_page(page)
    
    fill_auth_form(page)