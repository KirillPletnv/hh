from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from urllib.parse import urlparse, parse_qs

links_with_questions = []


def test_of_questions(driver, VACANCY_URL):
    try:
        # 1. Проверяем заголовок с учетом &nbsp;
        try:
            title = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located(
                    (By.XPATH, "//h2[contains(@data-qa, 'title') "
                              "and contains(., 'Ответьте')]")
                )
            )
            if title:
                print("Найден заголовок с вопросами")
                links_with_questions.append(VACANCY_URL)
                return True
        except:
            pass

        # 2. Проверяем URL на наличие теста
        current_url = driver.current_url
        if 'startedWithQuestion=true' in current_url or 'questionnaire' in current_url:
            print(f"Тест обнаружен в URL: {current_url}")
            links_with_questions.append(VACANCY_URL)
            return True

        return False

    except Exception as e:
        print(f"Ошибка проверки: {e}")
        return False



def test_of_countries(driver):
    try:
        button = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//span[contains(text(), 'Все равно откликнуться')]")))
        button.click()
        print("Кнопка -в-другой-стране- найдена и нажата.")
    except Exception as e:
        #print("Кнопка не найдена:", e)
        pass


def test_of_letter(driver):
    try:
        textarea = WebDriverWait(driver, 3).until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "textarea[data-qa='vacancy-response-popup-form-letter-input']")))
        text_to_enter = "Здравствуйте, я от дядьки Баира. Опыт python разработки/системного администрирования 3 года"
        textarea.send_keys(text_to_enter)
        print("Текст успешно введён в текстовое поле.")
        button = WebDriverWait(driver, 1).until(
            EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Откликнуться')]")))
        button.click()
        print("Кнопка 'Откликнуться' нажата.")
    except Exception as e:
        pass

def save_links_to_file(filename="links_with_questions.txt"):
    try:
        with open(filename, "a", encoding="utf-8") as file:
            for link in links_with_questions:
                file.write(link + "\n")
        print(f"Ссылки успешно сохранены в файл {filename}")
    except Exception as e:
        pass
    finally:
        print(links_with_questions)


def click_respond_button(driver):
    try:
        # Основной вариант кнопки (новый дизайн HH)
        respond_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Откликнуться')]"))
        )
        respond_button.click()
        print("Кнопка 'Откликнуться' найдена и нажата")
        return True

    except Exception as e:
        print(f"Не удалось найти основную кнопку отклика: {str(e)}")
        try:
            # Альтернативный вариант (старый дизайн)
            respond_button = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-qa='vacancy-response-link-top']"))
            )
            respond_button.click()
            print("Альтернативная кнопка отклика найдена и нажата")
            return True
        except Exception as e2:
            print(f"Не удалось найти альтернативную кнопку: {str(e2)}")
            return False