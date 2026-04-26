# 💼 HH Vacancy Analyzer

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![PostgreSQL](https://img.shields.io/badge/database-PostgreSQL-blue.svg)
![Requests](https://img.shields.io/badge/library-requests-green.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

---

## 📝 Описание

HH Vacancy Analyzer — это учебный проект, реализованный в рамках изучения работы с API, базами данных PostgreSQL
и объектно-ориентированного программирования (ООП) на Python.

Программа получает данные о компаниях и вакансиях с hh.ru, сохраняет их в базу данных и предоставляет удобный
интерфейс для анализа вакансий.

### Возможности:

- получение вакансий компаний через API hh.ru
- сохранение данных в PostgreSQL
- просмотр списка компаний и количества вакансий
- вывод всех вакансий с зарплатами и ссылками
- расчет средней зарплаты
- поиск вакансий с зарплатой выше средней
- поиск вакансий по ключевому слову

Используемые технологии:

- HeadHunter API (hh.ru)
- PostgreSQL
- requests
- psycopg2

---

## 🚀 Быстрый старт

### Требования

-   Python 3.9 или новее
-   PostgreSQL
-   Установленный pip

---

### Установка

1. Установите Poetry:
```bash
pip install poetry
```

2. Установите Git:
https://git-scm.com/downloads

3. Установите PostgreSQL:
https://www.postgresql.org/download/

4. Клонируйте репозиторий:
```bash
git clone git@github.com:GrandBalaxon/hh_vacancy_analyzer.git
```

```bash
cd hh_vacancy_analyzer
```

5. Установите зависимости:
```bash
poetry install
```

---

## ⚙️ Настройка

Создайте файл `database.ini`:

``` ini
[postgresql]
host=localhost
user=your_user
password=your_password
port=5432
```

---

## 🛠 Использование

### Запуск программы

Точкой входа является файл `main.py`.

``` bash
python main.py
```

---

### Сценарий работы

После запуска программа:

1. Запрашивает город.
2. Определяет `area_id` для hh.ru.
3. Получает вакансии выбранных компаний:

   * Yandex
   * VK
   * Sber
   * Tinkoff
   * Ozon
   * и другие
   
4. Создает базу данных и таблицы.
5. Сохраняет вакансии в PostgreSQL.
6. Предлагает пользователю выбрать действие:

   * список компаний и количество вакансий
   * просмотр всех вакансий
   * средняя зарплата
   * вакансии выше средней
   * поиск по ключевому слову

---

## 🧾 Логирование

В проекте используется модуль `logging`.

Логируются:

* API-запросы
* ошибки подключения
* операции с базой данных

Логи сохраняются в файл:
```
logs/application.log
```

---

## 📦 Структура проекта

```
hh-vacancy-analyzer/
│
├── data/
├── logs/
├── src/
│   ├── api/
│   │   ├── base_api.py
│   │   ├── hhapi.py
│   │   └── mockapi.py
│   │
│   ├── config.py
│   ├── db_manager.py
│   ├── utils.py
│   ├── vacancy.py
│
├── database.ini
├── main.py
├── pyproject.toml
└── README.md
```

---

## 📜 Лицензия

Этот проект распространяется под лицензией MIT.
