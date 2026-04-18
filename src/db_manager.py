import logging
import psycopg2

logger = logging.getLogger("db_manager")


class DBManager:
    """Класс для работы с базой данных."""

    def __init__(self, database_name: str, params: dict):
        self.database_name = database_name
        self.params = params

        self._create_database()

    def _create_database(self):
        """Создание базы данных и таблиц для сохранения данных о работодателе и вакансиях."""

        conn = psycopg2.connect(dbname='postgres', **self.params)
        conn.autocommit = True
        cur = conn.cursor()

        cur.execute(f"DROP DATABASE {self.database_name}")
        cur.execute(f"CREATE DATABASE {self.database_name}")

        conn.close()

        conn = psycopg2.connect(dbname=self.database_name, **self.params)

        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE employers (
                    employer_id INT PRIMARY KEY,
                    name VARCHAR NOT NULL,
                    url VARCHAR NOT NULL
                )
            """)

        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE vacancies (
                    vacancy_id INT PRIMARY KEY,
                    name VARCHAR NOT NULL,
                    salary_from VARCHAR(10),
                    salary_to VARCHAR(10),
                    url VARCHAR NOT NULL,
                    employer_id INT REFERENCES employers(employer_id)
                )
            """)

        conn.commit()
        conn.close()

    def get_companies_and_vacancies_count(self):
        """получает список всех компаний и количество вакансий у каждой компании."""
        pass

    def get_all_vacancies(self):
        """Метод для получения списка всех вакансий с указанием названия компании, названия вакансии и зарплаты и
        ссылки на вакансию."""
        pass

    def get_avg_salary(self):
        """Метод для получения средней зарплаты по вакансиям."""
        pass

    def get_vacancies_with_higher_salary(self):
        """Метод для получения списка всех вакансий, у которых зарплата выше средней по всем вакансиям."""
        pass

    def get_vacancies_with_keyword(self):
        """Метод для получения списка всех вакансий, в названии которых содержатся переданные в метод слова
        (например python)."""
        pass
