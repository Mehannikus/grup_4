import pytest
import allure
from playwright.sync_api import Page
from faker import Faker

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True
    }

@pytest.fixture(scope="session")
def fake():
    return Faker("ru_RU")

# Сохраняем ссылку на текущую страницу для глобального доступа
_global_page = None

@pytest.fixture(autouse=True)
def set_global_page(page: Page):
    global _global_page
    _global_page = page
    yield
    _global_page = None

# Магия: перехватываем каждый allure.step, чтобы делать скриншот в конце шага
original_step = allure.step

def step_with_screenshot(title):
    def decorator(func):
        # Вызываем оригинальный allure.step
        @original_step(title)
        def wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
                return result
            finally:
                # Этот блок выполнится строго в конце каждого шага
                try:
                    if _global_page:
                        screenshot = _global_page.screenshot(full_page=True)
                        allure.attach(
                            screenshot,
                            name=f"Скриншот после: {title}",
                            attachment_type=allure.attachment_type.PNG
                        )
                except Exception:
                    pass
        return wrapper
    return decorator

# Заменяем стандартный step на наш кастомный со скриншотами
allure.step = step_with_screenshot


