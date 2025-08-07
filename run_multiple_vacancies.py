import subprocess
import time

# Список вакансий для перебора
vacancies = [
    #"Системный администратор Linux",
    #"Инженер мониторинга",
    #"Инженер сопровождения linux",
    "SRE",
    #"Devops junior",
    "Django",
    "Python junior",
    #"Python",
    "Fast api",
    "Python developer",
    "Devops Junior"
]
exps = [ "no_exp", "1-3"]


# Запускаем основной скрипт для каждой вакансии
for vacancy in vacancies:
    print(f"\nЗапускаем скрипт для вакансии: {vacancy}")
    for experience in exps:
        print(f"\nЗапускаем скрипт для опыта - {experience}")
        command = [
            "python",
            "main.py",
            "--vacancy",
            f'"{vacancy}"',
            "--experience",
            f'"{experience}"',
        ]

        # Запускаем команду
        subprocess.run(" ".join(command), shell=True)

    # Небольшая пауза между запусками (по желанию)
    time.sleep(2)

print("Все вакансии обработаны!")