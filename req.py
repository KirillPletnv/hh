
# Заголовки, как у реального браузера
cookies2 = {
    'cfidsgib-w-hh': 'hJZFRSPfUvgL0F0yngmxxhsGJ4AwKjiBUh2IB8YXh2DBYISgCciLZN34qk6Etw97ykb5XB2iO4k2DalkTFHy4OG2WloPSIMwwsHAiYOyib2pJWfLlq8gNNRNJMJICNCcFxJO95WPnWGS1TBiSVG/IUqVy3xcdyZLhCMSOH6y',
    'crypted_hhuid': '6B547DD618314BCA2E638F4A584845A24F6D2955D8EE858B11ACFA1E426E0C92',
    '__ddg1_': '7zzGWdt8i7pSIzbvnefg',
    '__ddg2_': 'Z5xsJUruE5IcwyY0',
    '_xsrf': 'e5c4430ddc53d7f6e7a3bb553037b06b',
    'hhrole': 'applicant',
}

import requests
from bs4 import BeautifulSoup

# Инициализация сессии
session = requests.Session()

# Основные куки (добавьте свои актуальные значения)
cookies = {
    '_xsrf': 'e5c4430ddc53d7f6e7a3bb553037b06b',
    'hhtoken': '7vaKh6iLOnEMWXRhNTQVtuMeuxRw',
    'hhuid': 'tlB3AsL0Ku4LRWfUEjk34g--',
    'hhul': 'c592e746dace4c9bfcb6871f1a52f4160ba90c19ffdc5f6da8c4cf0c64ba1db7',
    'domain_sid': 'O8OMAz2oBxEsLPRi8KmMf%3A1750013594426',
    'gsscgib-w-hh': 'EufEI3O9jFiZxF+Y4g3fAdrONGWdPUoQghrI4PpI/pWnTwfyzIKqTtO/I7EMdktAnYnOIJKy/ERpCfIv8ZbbV/A4JIMFrvdLURUomHHJIpwWT2RAUKI3Tg+ah3w01f0fIdm185dbdMi9aaFPf1Zph3nVqamCnV+iBX4LpvcnV8//pnsdoFxQbTtLrpoJkQBMlqOaKrU+6/XchSN5MLW3S+u2VlpVxvBsq559ARYsADhhHURIRgMZjhGHCmVQmg==',
    'fgsscgib-w-hh': 'EFfB0f41f623c58bf69e6e3ec46cafa77f279d19',
    'hhrole': 'applicant',
    'sid': '1637455043',
}

# Полные браузерные заголовки
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
    'Referer': 'https://hh.ru/',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-origin',
}

# Устанавливаем куки и заголовки
session.headers.update(headers)
session.cookies.update(cookies)

# Делаем запрос
url = 'https://hh.ru/applicant/vacancy_response?vacancyId=86880878'
response = session.get(url)

# Проверяем ответ
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    print(soup)
    csrf_token = soup.find('div', class_='csrf')
    print(csrf_token)
    vacancies = soup.find_all('div', class_='vacancy-serp-item')
    print(f"Найдено вакансий: {len(vacancies)}")
    #print(response.content)
    cookies['_xsrf'] = csrf_token
    session.cookies.update(cookies)
    response = session.get(url)
    decoded_html = response.content.decode('utf-8')  # или другой кодировки, если указано

    with open('hh_resume_page.html', 'w', encoding='utf-8') as f:
        f.write(decoded_html)

    # Обновляем куки для следующих запросов
    new_cookies = response.cookies.get_dict()
    session.cookies.update(new_cookies)
else:
    print(f"Ошибка: {response.status_code}")