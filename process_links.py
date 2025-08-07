from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time


def process_links(file_path="links_with_questions.txt"):
    """
    Открывает каждую ссылку из файла в браузере и ждет, пока пользователь закроет окно.
    :param file_path: Путь к файлу со ссылками (по умолчанию 'links_with_questions.txt').
    """
    profile_path = "C:\\Users\\kiril\\AppData\\Local\\Google\\Chrome\\User Data"
    chrome_options = Options()
    chrome_options.add_argument(f"user-data-dir={profile_path}")
    chrome_options.add_argument("profile-directory=Default")
    driver_path = "chromedriver.exe"
    service = Service(executable_path=driver_path)
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            links = file.read().splitlines()
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return

    for link in links:
        print(f"Открываю ссылку: {link}")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        try:
            driver.get(link)
            print("Ожидаю, пока вы заполните данные... Закройте окно браузера, чтобы продолжить.")
            while True:
                try:
                    driver.title
                    time.sleep(1)
                except:
                    print("Окно браузера закрыто. Перехожу к следующей ссылке.")
                    break
        except Exception as e:
            print(f"Ошибка при обработке ссылки {link}: {e}")
        finally:
            driver.quit()

if __name__ == "__main__":
    process_links()