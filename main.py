import time

from src.api.hhapi import HeadHunterApi
from src.api.mockapi import MockApi
from src.config import config
from src.db_manager import DBManager
from src.utils import get_area_id, FALLBACK_COMPANIES

COMPANIES = {
    "Yandex": "1740",
    "VK": "15478",
    "Sber": "3529",
    "Tinkoff": "78638",
    "Ozon": "2180",
    "Alfa Bank": "80",
    "VTB": "4181",
    "MTS": "3776",
    "Tele2": "1122462",
    "Kaspersky": "1057",
}


def is_api_available(working_api: HeadHunterApi) -> bool:
    try:
        working_api.get_employers_vacancies("1740")
        return True
    except Exception:
        return False


def user_interaction() -> None:
    print("Добро пожаловать в hh-vacancy-analyzer.")

    while True:
        user_input = input("\nВведите город поиска вакансий: ")

        area_id = get_area_id(user_input)
        if area_id:
            print(f"Найден id для города {user_input} - {area_id}.")
            break
        else:
            print(f"Не удалось найти id для города {user_input}.")

    api = HeadHunterApi(area_id)

    if not is_api_available(api):
        print("\nHH API недоступен, используем MOCK данные.")
        api = MockApi()
    else:
        print("\nHH API доступен, начат поиск вакансий.")

    companies = COMPANIES if isinstance(api, HeadHunterApi) else FALLBACK_COMPANIES

    vacancies = []

    for name, employer_id in companies.items():
        print(f"Загружаем вакансии для {name}...")

        try:
            vacancies.extend(api.get_employers_vacancies(employer_id))
        except Exception as e:
            print(f"Ошибка для {name}: {e}")

        time.sleep(1)

    params = config()
    database = DBManager("hh_vacancy_analyzer", params)

    database.create_database()
    database.save_data_to_database(vacancies)

    print("\nДанные успешно загружены в БД.")

    while True:
        print("\nВыберите действие:")
        print("1 — Список компаний и количество вакансий")
        print("2 — Все вакансии")
        print("3 — Средняя зарплата")
        print("4 — Вакансии с зарплатой выше средней")
        print("5 — Поиск вакансий по ключевому слову")
        print("0 — Выход")

        choice = input("Ваш выбор: ")

        if choice == "1":
            result = database.get_companies_and_vacancies_count()
            for name, count in result:
                print(f"{name}: {count} вакансий")

        elif choice == "2":
            result = database.get_all_vacancies()
            for row in result:
                company, vacancy, salary_from, salary_to, url = row
                print(f"{company} | {vacancy} | {salary_from}-{salary_to} | {url}")

        elif choice == "3":
            avg_salary = database.get_avg_salary()
            print(f"Средняя зарплата: {avg_salary}")

        elif choice == "4":
            result = database.get_vacancies_with_higher_salary()
            for row in result:
                company, vacancy, salary_from, salary_to, url = row
                print(f"{company} | {vacancy} | {salary_from}-{salary_to} | {url}")

        elif choice == "5":
            keyword = input("Введите ключевое слово: ")
            result = database.get_vacancies_with_keyword(keyword)

            if not result:
                print("Ничего не найдено.")
            else:
                for row in result:
                    company, vacancy, salary_from, salary_to, url = row
                    print(f"{company} | {vacancy} | {salary_from}-{salary_to} | {url}")

        elif choice == "0":
            print("Выход из программы.")
            break

        else:
            print("Некорректный ввод, попробуйте снова.")


if __name__ == "__main__":
    user_interaction()
