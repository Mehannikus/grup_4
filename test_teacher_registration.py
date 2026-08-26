import time
import pytest
from playwright.sync_api import Page
from faker import Faker

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True
    }

def open_admin_page(page: Page):
    target_url = "https://103.137.248.13:8443/admin/login".strip()
    page.goto(target_url, timeout=60000)


def fill_auth_form(active_page: Page):
    print("Заполняем поля авторизации...")
    active_page.locator("#admin-login").fill("admin")
    active_page.locator("#admin-password").fill("admin123")
    active_page.locator("button[type='submit']").click()
    # time.sleep(5) 

def navigate_to_teachers(active_page: Page):
    print("Переходим в раздел 'Учителя'...")
    active_page.locator("a[href='/admin/teachers']").click()
    # time.sleep(5)

def click_create_button(active_page: Page):
    active_page.get_by_role("button", name="Создать", exact=True).click()
    # time.sleep(5)

def create_form(active_page: Page):
    fake = Faker("ru_RU")
    password = "1234"
    active_page.locator("#new-teacher-last-name").fill(fake.last_name())
    active_page.locator("#new-teacher-first-name").fill(fake.first_name())
    active_page.locator("#new-teacher-patronymic").fill(fake.middle_name())
    active_page.locator("#new-teacher-login").fill(fake.last_name())
    active_page.locator("#new-teacher-password").fill("password")
    time.sleep(5)
    active_page.get_by_role("button", name="Создать учителя", exact=True).click()


def test_admin_login_flow(page: Page):
    open_admin_page(page)

    fill_auth_form(page)

    navigate_to_teachers(page)

    click_create_button(page)

    create_form(page)