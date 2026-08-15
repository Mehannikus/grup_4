import time
import pytest
from playwright.sync_api import Page

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True  # Жестко прописываем игнорирование SSL-ошибок в коде
    }
# 1. ШАГ ОТКРЫТИЯ СТРАНИЦЫ
# Убрали префикс test_, чтобы pytest не запускал эту функцию как отдельный тест
def open_admin_page(page: Page):
    print("Открываем страницу сайта...")
    # Так как у вас в консоли была ошибка 'Timeout 30000ms exceeded',
    # увеличим время ожидания загрузки сайта до 60 секунд (60000)
    target_url = "https://103.137.248.13:8443/admin/login".strip()
    page.goto(target_url, timeout=60000)


# 2. ШАГ ЗАПОЛНЕНИЯ ФОРМЫ
# Переименовали аргумент в 'active_page', чтобы избежать конфликта фикстур
def fill_auth_form(active_page: Page):
    print("Заполняем поля авторизации...")
    active_page.locator("#admin-login").fill("admin")
    active_page.locator("#admin-password").fill("admin123")
    active_page.locator("button[type='submit']").click()
    time.sleep(5)  # Пауза, чтобы успеть увидеть заполненные поля


# 3. ЕДИНСТВЕННЫЙ ГЛАВНЫЙ ТЕСТ
# Pytest сам создаст браузер, передаст его в аргумент 'page' и закроет в конце теста
def test_admin_login_flow(page: Page):
    # Шаг А: Открываем сайт
    open_admin_page(page)

    # Шаг Б: Заполняем форму
    fill_auth_form(page)