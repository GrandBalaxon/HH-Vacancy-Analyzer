import logging

import psycopg2

logger = logging.getLogger("db_manager")


class DBManager:
    """Класс для работы с базой данных.

    Attributes:
        database_name (str): Имя базы данных
        params (dict): Словарь postgres параметров
    """

    def __init__(self, database_name: str, params: dict):
        self.database_name = database_name
        self.params = params

    def create_database(self) -> None:
        """Создание базы данных и таблиц для сохранения данных о работодателе и вакансиях."""

        conn = psycopg2.connect(dbname="postgres", **self.params)
        conn.autocommit = True

        try:
            with conn.cursor() as cur:
                cur.execute(f"DROP DATABASE IF EXISTS {self.database_name}")
                cur.execute(f"CREATE DATABASE {self.database_name}")
        finally:
            conn.close()

        conn = psycopg2.connect(dbname=self.database_name, **self.params)

        try:
            with conn.cursor() as cur:
                cur.execute("""
                        CREATE TABLE employers (
                            employer_id VARCHAR PRIMARY KEY,
                            name VARCHAR NOT NULL,
                            url VARCHAR NOT NULL
                        )
                    """)

                cur.execute("""
                        CREATE TABLE vacancies (
                            vacancy_id VARCHAR PRIMARY KEY,
                            name VARCHAR NOT NULL,
                            salary_from INT,
                            salary_to INT,
                            url VARCHAR NOT NULL,
                            employer_id VARCHAR NOT NULL REFERENCES employers(employer_id)
                        )
                    """)

            conn.commit()
            logger.info("База данных и таблицы успешно созданы.")

        finally:
            conn.close()

    def save_data_to_database(self, data: list[dict]) -> None:
        """Сохранение данных о работодателях и вакансиях в базу данных."""

        conn = psycopg2.connect(dbname=self.database_name, **self.params)

        try:
            with conn.cursor() as cur:
                for vacancy in data:
                    employer = vacancy.get("employer", {})
                    employer_id = employer.get("id")
                    employer_name = employer.get("name")
                    employer_url = f"https://hh.ru/employer/{employer_id}"

                    # Вставка данных в таблицу работодателя
                    cur.execute(
                        """
                        INSERT INTO employers (employer_id, name, url)
                        VALUES (%s, %s, %s)
                        ON CONFLICT (employer_id) DO NOTHING
                    """,
                        (employer_id, employer_name, employer_url),
                    )

                    salary = vacancy.get("salary")
                    salary_from = salary.get("from") if salary else None
                    salary_to = salary.get("to") if salary else None

                    vacancy_id = vacancy.get("id")
                    vacancy_name = vacancy.get("name")
                    vacancy_url = vacancy.get("alternate_url")

                    # Вставка данных в таблицу вакансий
                    cur.execute(
                        """
                        INSERT INTO vacancies (
                            vacancy_id,
                            name,
                            salary_from,
                            salary_to,
                            url,
                            employer_id
                        )
                        VALUES (%s, %s, %s, %s, %s, %s)
                        ON CONFLICT (vacancy_id) DO NOTHING
                    """,
                        (vacancy_id, vacancy_name, salary_from, salary_to, vacancy_url, employer_id),
                    )

            conn.commit()
            logger.info("Данные успешно сохранены в БД.")

        finally:
            conn.close()

    def get_companies_and_vacancies_count(self) -> list[tuple]:
        """получает список всех компаний и количество вакансий у каждой компании."""
        conn = psycopg2.connect(dbname=self.database_name, **self.params)

        try:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT e.name, COUNT(v.vacancy_id)
                    FROM employers e
                    LEFT JOIN vacancies v 
                        ON e.employer_id = v.employer_id
                    GROUP BY e.employer_id, e.name
                    ORDER BY COUNT(v.vacancy_id) DESC
                """)

                result = cur.fetchall()

            return result

        finally:
            conn.close()

    def get_all_vacancies(self) -> list[tuple]:
        """Метод для получения списка всех вакансий с указанием названия компании, названия вакансии и зарплаты и
        ссылки на вакансию."""
        conn = psycopg2.connect(dbname=self.database_name, **self.params)

        try:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT 
                        e.name AS company_name,
                        v.name AS vacancy_name,
                        v.salary_from,
                        v.salary_to,
                        v.url
                    FROM employers e
                    INNER JOIN vacancies v 
                        ON e.employer_id = v.employer_id;
                """)

                result = cur.fetchall()

            return result

        finally:
            conn.close()

    def get_avg_salary(self) -> float | None:
        """Метод для получения средней зарплаты по вакансиям."""
        conn = psycopg2.connect(dbname=self.database_name, **self.params)

        try:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT AVG((salary_from + salary_to) / 2)
                    FROM vacancies
                    WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL;
                """)

                result = cur.fetchone()

            return round(result[0]) if result and result[0] is not None else None

        finally:
            conn.close()

    def get_vacancies_with_higher_salary(self) -> list[tuple]:
        """Получает список вакансий с зарплатой выше средней."""
        conn = psycopg2.connect(dbname=self.database_name, **self.params)

        try:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT 
                        e.name AS company_name,
                        v.name AS vacancy_name,
                        v.salary_from,
                        v.salary_to,
                        v.url
                    FROM employers e
                    INNER JOIN vacancies v 
                        ON e.employer_id = v.employer_id
                    WHERE (v.salary_from + v.salary_to) / 2 > (
                        SELECT AVG((salary_from + salary_to) / 2)
                        FROM vacancies
                        WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL
                    )
                    AND v.salary_from IS NOT NULL 
                    AND v.salary_to IS NOT NULL;
                """)

                result = cur.fetchall()

            return result

        finally:
            conn.close()

    def get_vacancies_with_keyword(self, keyword: str) -> list[tuple]:
        """Метод для получения списка всех вакансий, в названии которых содержатся переданные в метод слова
        (например python)."""
        conn = psycopg2.connect(dbname=self.database_name, **self.params)

        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT 
                        e.name AS company_name,
                        v.name AS vacancy_name,
                        v.salary_from,
                        v.salary_to,
                        v.url
                    FROM employers e
                    INNER JOIN vacancies v 
                        ON e.employer_id = v.employer_id
                    WHERE v.name ILIKE %s
                """,
                    (f"%{keyword}%",),
                )

                result = cur.fetchall()

            return result

        finally:
            conn.close()
