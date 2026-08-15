from playwright.sync_api import sync_playwright
import time


def open_browser_and_page(playwright_instance):
    """Вспомогательная функция для создания браузера и страницы."""
    browser = playwright_instance.chromium.launch(headless=False)
    # Игнорируем ошибки SSL, так как используется IP-адрес
    context = browser.new_context(ignore_https_errors=True)
    page = context.new_page()
    return browser, context, page


def test_auth_admin(page):
    """Заполняет форму авторизации и нажимает кнопку входа."""
    print("Выполняем авторизацию...")
    try:
        page.locator("#admin-login").fill("admin")
        page.locator("#admin-password").fill("admin123")
        
        # Добавлен клик по кнопке входа (предполагаемый селектор)
        # Если селектор другой, замените его на актуальный
        submit_btn = page.locator("input[type='submit']")
        if submit_btn.count() > 0:
            submit_btn.first.click()
            print("Кнопка входа нажата.")
        else:
            print("⚠️ Кнопка входа не найдена, проверьте селектор.")
            
        time.sleep(5)  # Ждем загрузки после авторизации
    except Exception as e:
        print(f"Ошибка при авторизации: {e}")


def main():
    with sync_playwright() as p:
        browser, context, page = open_browser_and_page(p)
        
        try:
            # 1. Открываем страницу логина
            url = "https://103.137.248.13:8443/admin/login"
            print(f"Открываем страницу: {url}")
            page.goto(url, timeout=30000)
            time.sleep(3)  # Небольшая пауза для рендеринга
            
            # 2. Проверяем заголовок (опционально)
            title = page.title()
            print(f"Заголовок страницы: {title}")
            
            # 3. Выполняем авторизацию
            test_auth_admin(page)
            
            # 4. Пауза для наблюдения результата
            print("Тест завершен. Окно будет закрыто через 10 секунд...")
            time.sleep(10)
            
        except Exception as e:
            print(f"❌ Ошибка выполнения теста: {e}")
        finally:
            # Корректное закрытие ресурсов
            browser.close()
            print("Браузер закрыт.")


if __name__ == "__main__":
    main()