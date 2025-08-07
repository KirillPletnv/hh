from telnetlib import EC

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import os
import tempfile
import time

# 1. Настройка временного профиля
from selenium.webdriver.support.wait import WebDriverWait

temp_profile = tempfile.mkdtemp()  # Создаем временную папку для профиля

chrome_options = Options()
chrome_options.add_argument(f"user-data-dir={temp_profile}")  # Используем временный профиль
chrome_options.add_argument("--disable-extensions")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--remote-debugging-port=9222")

# 2. Явное указание пути к Chrome
chrome_options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# 3. Настройка сервиса с логами
service = Service(
    executable_path="chromedriver.exe",
    service_args=["--verbose", "--log-path=chromedriver.log"]
)

try:
    # 4. Инициализация драйвера с таймаутом
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # 5. Тестовый запрос с ожиданием
    driver.get("https://www.google.com")
    WebDriverWait(driver, 10).until(
        EC.title_contains("Google")
    )
    print("Успешное подключение с профилем!")
    print(f"Заголовок: {driver.title}")

except Exception as e:
    print(f"Ошибка: {str(e)}")
    # 6. Сохранение скриншота при ошибке
    #driver.save_screenshot("error.png")
    print("Скриншот ошибки сохранен как error.png")

finally:
    # 7. Корректное закрытие
    if 'driver' in locals():
        driver.quit()
    # Удаление временного профиля
    try:
        import shutil

        shutil.rmtree(temp_profile)
    except:
        pass