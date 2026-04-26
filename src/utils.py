import json
from pathlib import Path
from typing import Any, Dict, Optional

FALLBACK_COMPANIES = {
    "Yandex": "1740",
    "VK": "15478",
    "Sber": "3529",
    "T-Bank": "78638",
    "Ozon": "2180",
    "Alfa Bank": "80",
    "VTB": "4181",
    "MTS": "3776",
    "Tele2": "1122462",
    "Kaspersky": "1057",
}


def get_area_id(city_name: str) -> Optional[str]:
    """Возвращает id региона на HH по названию города."""

    file_path = Path(__file__).resolve().parent.parent / "data" / "hh_areas.json"

    with open(file_path, encoding="utf-8") as f:
        areas = json.load(f)

    def search(nodes: list[Dict[str, Any]]) -> Optional[str]:
        for area in nodes:
            if area["name"].lower() == city_name.lower():
                return area["id"]

            if area.get("areas"):
                found = search(area["areas"])
                if found:
                    return found

        return None

    return search(areas)


def print_menu() -> None:
    """Выводит меню в консоль."""
    print("\nВыберите действие:")
    print("1 — Список компаний и количество вакансий")
    print("2 — Все вакансии")
    print("3 — Средняя зарплата")
    print("4 — Вакансии с зарплатой выше средней")
    print("5 — Поиск вакансий по ключевому слову")
    print("0 — Выход\n")


def format_salary(salary_from, salary_to):
    """Возвращает строку с зарплатой или 'Не указана'."""
    if salary_from is not None and salary_to is not None:
        return f"{salary_from} – {salary_to} ₽"
    elif salary_from is not None:
        return f"от {salary_from} ₽"
    elif salary_to is not None:
        return f"до {salary_to} ₽"
    else:
        return "Не указана"


def print_vacancy(row, index=None):
    """Принимает кортеж (company, vacancy, salary_from, salary_to, url) и выводит строку."""
    company, vacancy, salary_from, salary_to, url = row
    salary_str = format_salary(salary_from, salary_to)
    prefix = f"{index}. " if index is not None else ""

    print(f"{prefix}{company} | {vacancy} | {salary_str} | {url}")
