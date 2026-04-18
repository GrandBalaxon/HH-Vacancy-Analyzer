class Vacancy:
    """
    Класс, представляющий вакансию, полученную с API hh.ru.

    Attributes:
        vacancy_id (str): Уникальный идентификатор вакансии.
        name (str): Название вакансии.
        salary_from (str | None): Нижняя граница зарплаты (если указана).
        salary_to (str | None): Верхняя граница зарплаты (если указана).
        url (str): Ссылка на вакансию.
        employer_id (str): Уникальный идентификатор компании (работодателя).
    """

    def __init__(
        self,
        vacancy_id: str,
        name: str,
        salary_from: str | None,
        salary_to: str | None,
        url: str,
        employer_id: str,
    ) -> None:
        self.vacancy_id = vacancy_id
        self.name = name
        self.salary_from = salary_from
        self.salary_to = salary_to
        self.url = url
        self.employer_id = employer_id

    @classmethod
    def from_api(cls, data: dict) -> "Vacancy":
        salary = data.get("salary") or {}

        return cls(
            vacancy_id=data["id"],
            name=data["name"],
            salary_from=salary.get("from"),
            salary_to=salary.get("to"),
            url=data["alternate_url"],
            employer_id=data["employer"]["id"],
        )
