import json
from pathlib import Path
from typing import Optional, Dict, Any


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


if __name__ == '__main__':
    area_id = get_area_id("Ташкент")
    print(area_id)
