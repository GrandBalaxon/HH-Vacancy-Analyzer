import json
from pathlib import Path

from src.api.base_api import VacancyAPI


class MockApi(VacancyAPI):
    """Мок-реализация API для получения вакансий из локального JSON-файла.

    При инициализации загружает данные из ``data/mock_vacancies.json``,
    расположенного в корне проекта. Позволяет эмулировать работу с hh.ru
    без отправки реальных запросов.
    """

    def __init__(self):
        current_file = Path(__file__).resolve()
        project_root = current_file.parent.parent.parent
        data_path = project_root / "data" / "mock_vacancies.json"

        with open(data_path, "r", encoding="utf-8") as f:
            self._data = json.load(f)

    def get_employers_vacancies(self, employer_id: str) -> list[dict]:
        return self._data.get(employer_id, [])
