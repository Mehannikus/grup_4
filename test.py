from playwright.sync_api import sync_playwright
import time


# def test_open_target_page():
#     # Запускаем Playwright
#     with sync_playwright() as p:
#         # 1. Запуск браузера (chromium, firefox или webkit)
#         # headless=False открывает видимое окно браузера, чтобы вы видели процесс
#         browser = p.chromium.launch(headless=False)

#         # 2. Создаем контекст с ИГНОРИРОВАНИЕМ ошибок безопасности SSL-сертификатов
#         context = browser.new_context(ignore_https_errors=True)

#         # 3. Открываем новую вкладку
#         page = context.new_page()

#         print("Открываем страницу сайта...")
#         # 4. Переходим по указанному IP и порту
#         # timeout=30000 (30 секунд) — максимальное время ожидания загрузки страницы
#         page.goto("https://103.137.248.13:8443", timeout=30000)
#         time.sleep(10)
        
        
def test_check_page_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(ignore_https_errors=True)
        page = context.new_page()

        print("Открываем страницу сайта...")
        page.goto("https://103.137.248.13:8443/admin/login", timeout=30000)
        time.sleep(10)


def test_auth_admin():
    test_check_page_title()  # Вызываем функцию для открытия страницы
    



id="admin-login"
id="admin-password"