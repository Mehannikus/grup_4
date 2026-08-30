import pytest
from playwright.sync_api import Page
from faker import Faker

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    # Задаем параметры мобильного Chrome на Android вручную
    return {
        **browser_context_args,
        "viewport": {"width": 412, "height": 915},  # Разрешение экрана Pixel 7
        "user_agent": "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
        "device_scale_factor": 2.625,
        "is_mobile": True,       # Включаем мобильный режим
        "has_touch": True,       # Включаем эмуляцию сенсорного экрана
        "ignore_https_errors": True,
    }

def open_admin_page(page: Page):
    print("Открываем страницу админки...")
    target_url = "https://103.137.248.13:8443/admin/login"
    page.goto(target_url, timeout=90000, wait_until="domcontentloaded")
    
    # Ждем появления формы логина
    page.wait_for_selector("#admin-login", timeout=30000)
    print("Страница загружена")

def fill_auth_form(active_page: Page):
    print("Заполняем форму авторизации...")
    
    # Ждем и заполняем логин
    login_field = active_page.locator("#admin-login")
    login_field.wait_for(state="visible", timeout=10000)
    login_field.scroll_into_view_if_needed()
    login_field.fill("admin")
    
    # Ждем и заполняем пароль
    password_field = active_page.locator("#admin-password")
    password_field.wait_for(state="visible", timeout=10000)
    password_field.scroll_into_view_if_needed()
    password_field.fill("admin123")
    
    # Кликаем кнопку входа
    submit_button = active_page.locator("button[type='submit']")
    submit_button.wait_for(state="visible", timeout=10000)
    submit_button.scroll_into_view_if_needed()
    submit_button.click()
    
    # Ждем загрузки после авторизации
    active_page.wait_for_load_state("networkidle", timeout=30000)
    print("Авторизация выполнена")

def navigate_to_teachers(active_page: Page):
    print("Переходим в раздел 'Учителя'...")
    
    # Проверяем, есть ли гамбургер-меню (мобильная версия)
    try:
        menu_button = active_page.locator(".navbar-toggler, .menu-toggle, [data-toggle='collapse']")
        if menu_button.is_visible(timeout=3000):
            print("Найдено мобильное меню, открываем...")
            menu_button.click()
            active_page.wait_for_timeout(1000)
    except:
        print("Мобильное меню не найдено или уже открыто, продолжаем")
    
    # Ищем ссылку на учителей
    teachers_link = active_page.locator("a[href='/admin/teachers']")
    teachers_link.wait_for(state="visible", timeout=10000)
    teachers_link.scroll_into_view_if_needed()
    teachers_link.click()
    
    active_page.wait_for_load_state("networkidle", timeout=30000)
    print("Раздел 'Учителя' открыт")

def click_create_button(active_page: Page):
    print("Нажимаем кнопку 'Создать'...")
    
    create_button = None
    
    # Вариант 1: Кнопка с ролью
    try:
        create_button = active_page.get_by_role("button", name="Создать", exact=True)
        create_button.wait_for(state="visible", timeout=5000)
    except:
        # Вариант 2: Кнопка с текстом
        try:
            create_button = active_page.locator("button:has-text('Создать'), a:has-text('Создать')")
            create_button.wait_for(state="visible", timeout=5000)
        except:
            # Вариант 3: Любая кнопка с классом btn-primary или similar
            create_button = active_page.locator(".btn-primary, .btn-success").filter(has_text="Создать")
            create_button.wait_for(state="visible", timeout=5000)
    
    create_button.scroll_into_view_if_needed()
    create_button.click()
    
    active_page.wait_for_load_state("networkidle", timeout=30000)
    print("Форма создания открыта")

def create_form(active_page: Page):
    print("Заполняем форму создания учителя...")
    fake = Faker("ru_RU")
    password = "1234"
    
    # Фамилия
    last_name_field = active_page.locator("#new-teacher-last-name")
    last_name_field.wait_for(state="visible", timeout=10000)
    last_name_field.scroll_into_view_if_needed()
    last_name_field.fill(fake.last_name())
    
    # Имя
    first_name_field = active_page.locator("#new-teacher-first-name")
    first_name_field.wait_for(state="visible", timeout=10000)
    first_name_field.scroll_into_view_if_needed()
    first_name_field.fill(fake.first_name())
    
    # Отчество
    patronymic_field = active_page.locator("#new-teacher-patronymic")
    patronymic_field.wait_for(state="visible", timeout=10000)
    patronymic_field.scroll_into_view_if_needed()
    patronymic_field.fill(fake.middle_name())
    
    # Логин
    login_field = active_page.locator("#new-teacher-login")
    login_field.wait_for(state="visible", timeout=10000)
    login_field.scroll_into_view_if_needed()
    login_field.fill(fake.last_name())
    
    # Пароль
    password_field = active_page.locator("#new-teacher-password")
    password_field.wait_for(state="visible", timeout=10000)
    password_field.scroll_into_view_if_needed()
    password_field.fill(password)
    
    # Прокручиваем вниз к кнопке создания (важно для мобильных экранов)
    active_page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    active_page.wait_for_timeout(1000)
    
    # Кнопка "Создать учителя"
    submit_button = None
    try:
        submit_button = active_page.get_by_role("button", name="Создать учителя", exact=True)
        submit_button.wait_for(state="visible", timeout=10000)
    except:
        try:
            submit_button = active_page.locator("button:has-text('Создать учителя'), input[value='Создать учителя']")
            submit_button.wait_for(state="visible", timeout=10000)
        except:
            submit_button = active_page.locator("button[type='submit'], .btn-primary").filter(has_text="Создать")
            submit_button.wait_for(state="visible", timeout=10000)
    
    submit_button.scroll_into_view_if_needed()
    submit_button.click()
    
    # Ждем завершения операции
    active_page.wait_for_load_state("networkidle", timeout=30000)
    print("Учитель создан")

def test_admin_login_flow(page: Page):
    try:
        open_admin_page(page)
        fill_auth_form(page)
        navigate_to_teachers(page)
        click_create_button(page)
        create_form(page)
        print("Тест успешно завершен!")
    except Exception as e:
        print(f"Ошибка в тесте: {str(e)}")
        # Делаем скриншот при ошибке для удобной отладки
        page.screenshot(path=f"error_screenshot_{int(page.evaluate('Date.now()'))}.png")
        raise