import json
from pathlib import Path
from typing import Optional, Dict, Any

FALLBACK_COMPANIES = {"Yandex": "1740", "VK": "15478", "Sber": "3529"}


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
