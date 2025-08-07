from alerts import test_of_questions, test_of_countries, test_of_letter, save_links_to_file
import argparse
from service import vacancies, print_data, fetch_vacancies, print_vacancies_obj, total_vacancies, apply_to_all_vacancies


parser = argparse.ArgumentParser(description="Поиск вакансий на HH.ru")
parser.add_argument("--vacancy", type=str, required=True, help="Название вакансии для поиска")
parser.add_argument("--experience", type=str, default=None, help="Уровень опыта (например, 'no_exp', '1-3', '3-6', '6+')")
args = parser.parse_args()


experience_levels = {"no_exp": "noExperience", "1-3": "between1And3", "3-6": "between3And6", "6+": "moreThan6"}
experience_level = experience_levels.get(args.experience)
page = 0
vacancy_name = args.vacancy


if __name__ == "__main__":
    data_objs = fetch_vacancies(args.vacancy, experience_level)
    total_vacancies(data_objs)
    print_vacancies_obj(data_objs)
    apply_to_all_vacancies(data_objs)
    save_links_to_file()
