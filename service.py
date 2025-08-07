import time

import requests
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service

from alerts import click_respond_button, test_of_questions, test_of_countries, test_of_letter


def init_driver():
    profile_path = "C:\\Users\\kiril\\AppData\\Roaming\\Mozilla\\Firefox\\Profiles\\8ypp3q50.default-release-1748774132142"
    firefox_options = Options()
    firefox_options.profile = profile_path
    firefox_options.set_preference("accept_insecure_certs", True)
    firefox_options.set_preference("dom.webdriver.enabled", False)
    service = Service(executable_path="geckodriver.exe")
    return webdriver.Firefox(service=service, options=firefox_options)


def vacancies(page=0, vacancy_name="разработчик", experience_level=None):
    params = {'text': f'NAME:{vacancy_name}', 'page': page, 'per_page': 100, 'order_by': 'publication_time', 'date_from': '2025-07-15', 'employment': 'full', 'schedule': 'remote'}
    if experience_level:
        params['experience'] = experience_level
    req = requests.get('https://api.hh.ru/vacancies', params)
    data = req.json()
    req.close()
    return data

def print_data(data: dict, data_objs: list):
    if "items" in data:
        data_objs.extend(data["items"])
        print(f"Добавлено {len(data['items'])} вакансий с страницы {data.get('page')}")

def fetch_vacancies(vacancy_name, experience_level=None):
    data_objs = []
    page = 0
    processed_links = load_processed_links()
    while True:
        data = vacancies(page=page, vacancy_name=vacancy_name, experience_level=experience_level)
        if not data.get("items"):
            break
        new_items = [item for item in data["items"] if item.get("apply_alternate_url") not in processed_links]
        if new_items:
            data_objs.extend(new_items)
            print(f"Добавлено {len(new_items)} вакансий с страницы {data.get('page')}")
        else:
            print(f"Все вакансии на странице {data.get('page')} уже были обработаны ранее")
        page += 1
        time.sleep(1)
        if len(new_items) < len(data["items"]):
            break
    return data_objs


def print_vacancies_obj(data_objs:[]):
    for vacancy in data_objs:
        print("Название вакансии:", vacancy.get("name"))
        print("Работодатель:", vacancy.get("employer", {}).get("name"))
        print("Зарплата:", vacancy.get("salary"))
        print("Ссылка на вакансию:", vacancy.get("alternate_url"))
        print("Ссылка на отклик:", vacancy.get("apply_alternate_url"))
        print("Опыт работы:", vacancy.get("experience", {}).get("name"))
        print("График работы:", vacancy.get("schedule", {}).get("name"))
        print("Описание вакансии:", vacancy.get("description"))
        print("-----------------------")



def total_vacancies(data_objs):
    vacancy_count = len(data_objs)
    print(f"Общее количество вакансий: {vacancy_count}")


def connect(vacancy):
    VACANCY_URL = vacancy
    driver = init_driver()

    try:
        print(f"Переход по URL: {VACANCY_URL}")
        driver.get(VACANCY_URL)
        time.sleep(2)
        click_respond_button(driver)

        try:
            time.sleep(1)
            test_of_questions(driver, VACANCY_URL)
            test_of_countries(driver)
            test_of_letter(driver)
            time.sleep(2)
        except Exception as e:
            print(f"Не удалось найти/нажать кнопку 'Откликнуться': {e}")

    except Exception as e:
        print(f"Критическая ошибка при подключении: {e}")

    finally:
        driver.quit()


def apply_to_all_vacancies(local_data_objs):
    processed_links = load_processed_links()
    for vacancy in local_data_objs:
        apply_url = vacancy.get("apply_alternate_url")
        if apply_url and apply_url not in processed_links:
            print(f"Отправка отклика на вакансию: {vacancy.get('name')}")
            connect(apply_url)
            save_processed_link(apply_url)
            time.sleep(2)


def load_processed_links(filename="processed_links.txt"):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return set(line.strip() for line in file if line.strip())
    except FileNotFoundError:
        return set()


def save_processed_link(link, filename="processed_links.txt"):
    with open(filename, 'a', encoding='utf-8') as file:
        file.write(link + '\n')
