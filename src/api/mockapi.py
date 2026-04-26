from src.api.base_api import VacancyAPI


class MockApi(VacancyAPI):
    def get_employers_vacancies(self, employer_id: str) -> list[dict]:
        data = {
            "1740": [  # Yandex
                {
                    "id": "132167779",
                    "name": "Стажер-разработчик бэкенда (C++, Python)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/132167779",
                    "employer": {"id": "1740", "name": "Яндекс"},
                    "area": {"id": "66", "name": "Нижний Новгород"},
                    "snippet": {"requirement": "Знание Python или C++", "responsibility": "Разработка сервисов"},
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "132167780",
                    "name": "Python Backend Developer (Сервисы поиска)",
                    "salary": {"from": 200000, "to": 350000},
                    "alternate_url": "https://hh.ru/vacancy/132167780",
                    "employer": {"id": "1740", "name": "Яндекс"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Python, Django/FastAPI",
                        "responsibility": "Разработка backend сервисов",
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "132167781",
                    "name": "Data Engineer",
                    "salary": {"from": 250000, "to": 400000},
                    "alternate_url": "https://hh.ru/vacancy/132167781",
                    "employer": {"id": "1740", "name": "Яндекс"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {"requirement": "SQL, Python, Spark", "responsibility": "Пайплайны данных"},
                    "schedule": {"id": "remote", "name": "Удалённая работа"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
                {
                    "id": "128049376",
                    "name": "Разработчик на Python в Яндекс ID",
                    "salary": None,
                    "alternate_url": "https://spb.hh.ru/vacancy/128049376",
                    "employer": {"id": "1740", "name": "Яндекс"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Бэкенд на Python, реляционные БД, распределённые системы, Python/Go, умение тестировать код",
                        "responsibility": "Разработка и оптимизация сервисов, обеспечение безопасности пользовательских данных, улучшение производительности"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "moreThan6", "name": "Более 6 лет"},
                },
                {
                    "id": "92475709",
                    "name": "Разработчик бэкенда на Python и Go в Вертикали",
                    "salary": None,
                    "alternate_url": "https://ekaterinburg.hh.ru/vacancy/92475709",
                    "employer": {"id": "1740", "name": "Яндекс"},
                    "area": {"id": "3", "name": "Екатеринбург"},
                    "snippet": {
                        "requirement": "Python и Go, коммерческая разработка от 3 лет, алгоритмы и структуры данных, проектирование веб-приложений (Docker, PostgreSQL, Redis, gRPC)",
                        "responsibility": "Проектирование архитектуры и разработка продуктовых фич для Вертикалей (Авто.ру, Путешествия, Недвижимость), развитие инфраструктуры"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
            ],
            "15478": [  # VK
                {
                    "id": "232167779",
                    "name": "Backend Developer (Python, Django)",
                    "salary": {"from": 180000, "to": 300000},
                    "alternate_url": "https://hh.ru/vacancy/232167779",
                    "employer": {"id": "15478", "name": "VK"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {"requirement": "Python, Django, PostgreSQL", "responsibility": "Разработка API"},
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "232167780",
                    "name": "Python Developer (Highload)",
                    "salary": {"from": 250000, "to": 420000},
                    "alternate_url": "https://hh.ru/vacancy/232167780",
                    "employer": {"id": "15478", "name": "VK"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Async Python, Redis, Kafka",
                        "responsibility": "Высоконагруженные сервисы",
                    },
                    "schedule": {"id": "remote", "name": "Удалённая работа"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
                {
                    "id": "232167781",
                    "name": "Frontend Developer (React)",
                    "salary": {"from": 150000, "to": 250000},
                    "alternate_url": "https://hh.ru/vacancy/232167781",
                    "employer": {"id": "15478", "name": "VK"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {"requirement": "React, TypeScript", "responsibility": "UI разработка"},
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
            ],
            "3529": [  # Sber
                {
                    "id": "332167779",
                    "name": "Python Developer (Fintech)",
                    "salary": {"from": 170000, "to": 310000},
                    "alternate_url": "https://hh.ru/vacancy/332167779",
                    "employer": {"id": "3529", "name": "Сбер"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {"requirement": "Python, REST API", "responsibility": "Финансовые сервисы"},
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "332167780",
                    "name": "Data Scientist",
                    "salary": {"from": 220000, "to": 380000},
                    "alternate_url": "https://hh.ru/vacancy/332167780",
                    "employer": {"id": "3529", "name": "Сбер"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {"requirement": "ML, Python, Pandas", "responsibility": "Модели машинного обучения"},
                    "schedule": {"id": "remote", "name": "Удалёнка"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
                {
                    "id": "332167781",
                    "name": "Java Developer",
                    "salary": {"from": 160000, "to": 270000},
                    "alternate_url": "https://hh.ru/vacancy/332167781",
                    "employer": {"id": "3529", "name": "Сбер"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {"requirement": "Java, Spring", "responsibility": "Backend разработка"},
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
            ],
            "78638": [  # T-Bank
                {
                    "id": "78638001",
                    "name": "Представитель Т-Банка",
                    "salary": {"from": 120000, "to": None},
                    "alternate_url": "https://hh.ru/vacancy/78638001",
                    "employer": {"id": "78638", "name": "T-Bank"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Работа с клиентами",
                        "responsibility": "Встречи с клиентами"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "78638002",
                    "name": "Представитель в Т-Бизнес",
                    "salary": {"from": 150000, "to": None},
                    "alternate_url": "https://hh.ru/vacancy/78638002",
                    "employer": {"id": "78638", "name": "T-Bank"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Работа с клиентами",
                        "responsibility": "Встречи с клиентами"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "78638003",
                    "name": "Младший специалист по фрод-мониторингу",
                    "salary": {"from": 75600, "to": 108000},
                    "alternate_url": "https://hh.ru/vacancy/78638003",
                    "employer": {"id": "78638", "name": "T-Bank"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Аналитика, работа с процессами",
                        "responsibility": "Консультирование, мониторинг операций"
                    },
                    "schedule": {"id": "remote", "name": "Удалённая работа"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "78638004",
                    "name": "Представитель Т-Бизнес",
                    "salary": {"from": 150000, "to": None},
                    "alternate_url": "https://hh.ru/vacancy/78638004",
                    "employer": {"id": "78638", "name": "T-Bank"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Работа с клиентами",
                        "responsibility": "Встречи с клиентами"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
            ],
            "2180": [  # Ozon
                {
                    "id": "132478681",
                    "name": "Оператор call-центра",
                    "salary": {"from": 46000, "to": None},
                    "alternate_url": "https://spb.hh.ru/vacancy/132478681",
                    "employer": {"id": "2180", "name": "Ozon"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Желание развиваться в сфере HR; Умение обращаться с компьютерными программами на 'ты'; Ключевые навыки: Телефонные переговоры, Деловое общение, Работа с базами данных",
                        "responsibility": "Заниматься поиском персонала на массовые позиции (складская логистика); Проводить первичные телефонные интервью, оценивать кандидатов (в рамках скриптов); Совершать в день около 130 звонков; Вести внутреннюю отчетность по подбору персонала с занесением данных в программу"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                }
                ,
                {
                    "id": "97216941",
                    "name": "Начальник участка / смены",
                    "salary": {"from": 100000, "to": 150000},
                    "alternate_url": "https://hh.ru/vacancy/97216941",
                    "employer": {"id": "2180", "name": "Ozon"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Опыт управления складом, WMS/SAP",
                        "responsibility": "Контроль смены, управление персоналом, выполнение KPI"
                    },
                    "schedule": {"id": "shift", "name": "Сменный график"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "131739017",
                    "name": "Специалист по обслуживанию и ремонту",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/131739017",
                    "employer": {"id": "2180", "name": "Ozon"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Технические навыки",
                        "responsibility": "Обслуживание оборудования"
                    },
                    "schedule": {"id": "shift", "name": "Сменный график"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "131964232",
                    "name": "Специалист по административно-хозяйственной деятельности",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/131964232",
                    "employer": {"id": "2180", "name": "Ozon"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Документооборот, организация процессов",
                        "responsibility": "Административная поддержка"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "129803822",
                    "name": "Инженер по автоматизации тестирования (Python, API)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/129803822",
                    "employer": {"id": "2180", "name": "Ozon"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Python, PyTest, API, Docker, Git",
                        "responsibility": "Разработка автотестов, тестирование backend"
                    },
                    "schedule": {"id": "remote", "name": "Удалённая работа"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                }
            ],
            "80": [  # Alfa Bank
                {
                    "id": "128734425",
                    "name": "Senior Python Developer (AI Platform)",
                    "salary": None,  # Обсуждается на собеседовании
                    "alternate_url": "https://hh.ru/vacancy/128734425",
                    "employer": {"id": "80", "name": "Альфа-Банк"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "5+ лет Python backend (ООП, asyncio, threading), FastAPI/gRPC, MCP, Postgres/Redis, очереди Kafka/RabbitMQ, векторные БД + RAG, OpenTelemetry, опыт с LLM-интеграциями.",
                        "responsibility": "Развитие core-движка исполнения AI-графов (состояние, чекпоинты, трейсинг), проектирование и развитие публичных API (REST/gRPC), подключение корпоративных систем как 'инструментов' агентов, оптимизация производительности LLM-сценариев."
                    },
                    "schedule": {"id": "remote", "name": "Удалённая работа"},
                    "experience": {"id": "moreThan6", "name": "Более 6 лет"},
                },
                {
                    "id": "129818433",
                    "name": "Senior Python разработчик (умный ассистент)",
                    "salary": None,  # Обсуждается на собеседовании
                    "alternate_url": "https://hh.ru/vacancy/129818433",
                    "employer": {"id": "80", "name": "Альфа-Банк"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Глубокое знание Python 3.x (3.8+) от 3 лет, опыт в области ИИ (промптинг, токенизация, RAG), asyncio, асинхронное программирование, requests, pandas, numpy, опыт с Django/Flask (FastAPI как преимущество), PostgreSQL, MySQL, MongoDB, Redis, Docker, CI/CD, unit-тесты, очереди сообщений RabbitMQ/Kafka.",
                        "responsibility": "Разработка, тестирование и поддержка backend-систем на Python, участие в проектировании архитектуры, оптимизация производительности, интеграция с внешними API и сервисами, написание чистого кода, code review и менторинг."
                    },
                    "schedule": {"id": "remote", "name": "Удалённая работа"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
                {
                    "id": "130005699",
                    "name": "Инженер по защите данных и автоматизации на Python (Middle/Senior)",
                    "salary": None,  # Не указана
                    "alternate_url": "https://hh.ru/vacancy/130005699",
                    "employer": {"id": "80", "name": "Альфа-Банк"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Опыт работы в IT или ИБ от 2 лет, знание SQL и СУБД (MS SQL, Oracle, DB2, PostgreSQL, MongoDB, MySQL), навыки программирования на Python (приоритетно), опыт работы с регулярными выражениями, большими объёмами данных, технический английский.",
                        "responsibility": "Обеспечение комплексного контроля процессов маскирования данных в разнородных системах банковской инфраструктуры, разработка механизмов выявления чувствительной информации, автоматизация процедур верификации на Python."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
            ],
            "4181": [  # VTB
                {
                    "id": "vtb_senior_fullstack_python_react",
                    "name": "Senior Fullstack разработчик (Python+React)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/130791325",
                    "employer": {"id": "4181", "name": "ВТБ Капитал"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "5+ лет опыта с React/TypeScript, опыт разработки фронтенд-компонентов, понимание принципов работы производных финансовых инструментов, знание Python для взаимодействия с бэкендом.",
                        "responsibility": "Разработка и оптимизация фронтенда для платформы финансовых инструментов, разработка API, нагрузочное тестирование, участие в проектировании архитектуры системы."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "moreThan6", "name": "Более 6 лет"},
                },
                {
                    "id": "vtb_python_expert_credit",
                    "name": "Эксперт (SQL, Python) в отдел разработки систем принятия кредитного решения",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/128734425",
                    "employer": {"id": "4181", "name": "ПАО ВТБ, Технологический блок"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Знание Python, SQL, опыт работы с хранилищами данных",
                        "responsibility": "Разработка и оптимизация систем принятия кредитных решений, анализ данных"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "vtb_junior_ds_rnd",
                    "name": "Junior / Middle Data Scientist в стрим моделирования R'n'D",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/129639079",
                    "employer": {"id": "4181", "name": "ПАО ВТБ, Подразделения Поддержки и Контроля"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Уверенное владение Python, знание алгоритмов машинного обучения",
                        "responsibility": "Участие в R&D проектах, разработка и внедрение ML-моделей"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "vtb_senior_fullstack_react",
                    "name": "Senior Fullstack разработчик (Python+React)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/130791325",
                    "employer": {"id": "4181", "name": "ВТБ Капитал"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Опыт разработки на Python и React от 6 лет, знание архитектуры высоконагруженных систем",
                        "responsibility": "Разработка и поддержка fullstack-приложений, наставничество"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "moreThan6", "name": "Более 6 лет"},
                },
                {
                    "id": "vtb_sales_specialist_product",
                    "name": "Специалист по продажам банковских продуктов",
                    "salary": {"from": 140000, "to": None},
                    "alternate_url": "https://hh.ru/vacancy/131966371",
                    "employer": {"id": "4181", "name": "ПАО ВТБ, Розничный бизнес"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Коммуникабельность, желание работать с людьми",
                        "responsibility": "Прямые продажи банковских продуктов, консультирование клиентов"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "vtb_operator_call_center",
                    "name": "Оператор контакт-центра",
                    "salary": {"from": 52500, "to": None},
                    "alternate_url": "https://samara.hh.ru/vacancy/126551848",
                    "employer": {"id": "4181", "name": "ПАО ВТБ, Сеть и контакт-центр"},
                    "area": {"id": "2", "name": "Самара"},
                    "snippet": {
                        "requirement": "Грамотная речь, стрессоустойчивость, знание ПК",
                        "responsibility": "Консультирование клиентов по телефону, работа в CRM-системе"
                    },
                    "schedule": {"id": "shift", "name": "Сменный график"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "vtb_client_manager_reserve",
                    "name": "Клиентский менеджер (группа резерва)",
                    "salary": {"from": 130000, "to": None},
                    "alternate_url": "https://hh.ru/vacancy/132211839",
                    "employer": {"id": "4181", "name": "ПАО ВТБ, Сеть и контакт-центр"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Опыт в продажах или обслуживании клиентов будет преимуществом",
                        "responsibility": "Работа с действующими клиентами, продажа банковских продуктов"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "vtb_intern_novice",
                    "name": "Начинающий специалист (Стажёр ВТБ)",
                    "salary": {"from": 50000, "to": None},
                    "alternate_url": "https://m.hh.ru/vacancy/131752313",
                    "employer": {"id": "4181", "name": "ПАО ВТБ, Розничный бизнес"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Желание развиваться в банковской сфере, базовые знания ПК",
                        "responsibility": "Помощь в операционной работе, обучение под руководством наставника"
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                }
            ],
            "3776": [  # MTS
                {
                    "id": "129348145",
                    "name": "LLM/AI Engineer (Python) МТС Линк",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/129348145",
                    "employer": {"id": "3776", "name": "МТС"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Опыт разработки более 5 лет. Понимание RAG, Context engineering, embeddings. Знание Python (FastAPI, asyncio, Pydantic). Опыт работы с Redis, RabbitMQ/Kafka, PostgreSQL, ClickHouse, векторными БД, Docker.",
                        "responsibility": "Проектирование и разработка Python-микросервисов для LLM-функций (суммаризация, авто-протоколы, умные ответы). Сбор и улучшение RAG-пайплайнов. Проектирование промптов и системных инструкций. Оптимизация качества и задержек."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
                {
                    "id": "131712931",
                    "name": "Junior Python developer [CICADA8]",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/131712931",
                    "employer": {"id": "3776", "name": "МТС"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Знание Python, SQL. Опыт работы с Postgres, Clickhouse. Опыт использования Docker (+ compose). Опыт написания unit тестов. Умение работать с GIT.",
                        "responsibility": "Разработка сервисов (AI агентов, микросервисов для взаимодействий). Участие в код-ревью. Ведение задач в YouTrack."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "130221224",
                    "name": "Инженер автоматизации тестирования (Python)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/130221224",
                    "employer": {"id": "3776", "name": "МТС Банк"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Python, Docker, Pytest, Allure, PlayWright, SQL (JOIN, группировки), Git, Linux. Опыт в продуктовой команде. Понимание CI/CD.",
                        "responsibility": "Функциональное и нагрузочное тестирование. Автоматизация тестов API и Web UI. Реализация CI/CD пайплайнов. Документирование багов и тестовой документации."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
                {
                    "id": "131752313",
                    "name": "Менеджер по продажам в салон МТС",
                    "salary": {"from": 90000, "to": None},
                    "alternate_url": "https://hh.ru/vacancy/131752313",
                    "employer": {"id": "3776", "name": "МТС"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Коммуникабельность, умение устанавливать контакт. Опыт в продажах приветствуется, но не обязателен.",
                        "responsibility": "Рассказывать клиентам о преимуществах связи МТС и домашнего интернета, цифрового ТВ в салонах связи. Предлагать дополнительные услуги и принимать заявки на подключение."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "132026959",
                    "name": "Инженер разработки проектов фиксированной сети",
                    "salary": {"from": 58800, "to": None},
                    "alternate_url": "https://hh.ru/vacancy/132026959",
                    "employer": {"id": "3776", "name": "МТС"},
                    "area": {"id": "66", "name": "Нижний Новгород"},
                    "snippet": {
                        "requirement": "Высшее/среднее специальное образование (телекоммуникации/связь). Знание принципов построения фиксированных сетей. Уверенное владение Microsoft Office.",
                        "responsibility": "Участвовать в разработке технических решений и проектов фиксированных сетей. Формировать технические запросы. Участвовать в процессе оценки затрат."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "129884672",
                    "name": "Оператор кол-центра МТС",
                    "salary": {"from": 49500, "to": 56000},
                    "alternate_url": "https://angarsk.hh.ru/vacancy/129884672",
                    "employer": {"id": "3776", "name": "МТС"},
                    "area": {"id": "66", "name": "Нижний Новгород"},
                    "snippet": {
                        "requirement": "Грамотная речь, навыки работы с ПК, высокая обучаемость. Опыт работы в кол-центре приветствуется.",
                        "responsibility": "Консультировать клиентов по услугам компании. Обрабатывать входящие звонки. Работать с возражениями. Заполнять заявки в системе."
                    },
                    "schedule": {"id": "shift", "name": "Сменный график"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
            ],
            "1122462": [  # Tele2 (T2)
                {
                    "id": "98765430",
                    "name": "Менеджер по развитию корпоративных продаж",
                    "salary": {"from": None, "to": 187840},
                    "alternate_url": "https://hh.ru/vacancy/98765430",
                    "employer": {"id": "1122462", "name": "Tele2 (T2)"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Опыт в B2B-продажах от 1 года, знание рынка телеком-услуг, навыки ведения переговоров.",
                        "responsibility": "Активный поиск и привлечение корпоративных клиентов, проведение презентаций, выполнение плана продаж."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "98765431",
                    "name": "Специалист по удержанию клиентов",
                    "salary": {"from": 35000, "to": 55000},
                    "alternate_url": "https://hh.ru/vacancy/98765431",
                    "employer": {"id": "1122462", "name": "Tele2 (T2)"},
                    "area": {"id": "2", "name": "Санкт-Петербург"},
                    "snippet": {
                        "requirement": "Грамотная речь, стрессоустойчивость, опыт работы с возражениями, уверенный пользователь ПК.",
                        "responsibility": "Обработка входящих обращений, консультирование, удержание и сохранение клиентской базы."
                    },
                    "schedule": {"id": "shift", "name": "Сменный график"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "98765432",
                    "name": "Системный аналитик (Интеграции)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/98765432",
                    "employer": {"id": "1122462", "name": "Tele2 (T2)"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Опыт работы системным аналитиком от 2 лет, знание SQL, опыт интеграции REST/SOAP.",
                        "responsibility": "Проектирование интеграционных решений, написание технической документации, взаимодействие с командами разработки."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "98765433",
                    "name": "Оператор call-центра (удаленно)",
                    "salary": {"from": 29000, "to": None},
                    "alternate_url": "https://hh.ru/vacancy/98765433",
                    "employer": {"id": "1122462", "name": "Tele2 (T2)"},
                    "area": {"id": "3", "name": "Екатеринбург"},
                    "snippet": {
                        "requirement": "Внимательность, хорошая дикция, базовые навыки работы с компьютером.",
                        "responsibility": "Консультирование абонентов по услугам связи, работа в CRM-системе, прием входящих звонков."
                    },
                    "schedule": {"id": "remote", "name": "Удаленная работа"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "98765434",
                    "name": "Data Scientist (Рекомендательные системы)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/98765434",
                    "employer": {"id": "1122462", "name": "Tele2 (T2)"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Знание Python (Pandas, Sklearn, PyTorch), SQL, опыт построения ML-моделей от 3 лет.",
                        "responsibility": "Разработка и внедрение алгоритмов машинного обучения, анализ больших данных, A/B тестирование."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
            ],
            "1057": [  # Kaspersky
                {
                    "id": "131021187",
                    "name": "Стажёр backend-разработчик",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/131021187",
                    "employer": {"id": "1057", "name": "Лаборатория Касперского"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Python 3.12+, FastAPI, опыт работы с БД: PostgreSQL, Elasticsearch/OpenSearch, SQLAlchemy.",
                        "responsibility": "Участие в развитии серверной части аналитических систем, реализация клиент-серверного взаимодействия, поддержка решений."
                    },
                    "schedule": {"id": "flexible", "name": "Гибкий график"},
                    "experience": {"id": "noExperience", "name": "Нет опыта"},
                },
                {
                    "id": "129718947",
                    "name": "SDET Python (Sandbox)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/129718947",
                    "employer": {"id": "1057", "name": "Лаборатория Касперского"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Python, PyTest (приветствуется), SQL, Linux, опыт автоматизации тестирования от 3 лет, знание сетевых технологий/Docker.",
                        "responsibility": "Разработка и поддержка автотестов (pytest), создание тестовых сценариев, проведение нагрузочного, интеграционного и UAT тестирования."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
                {
                    "id": "130080154",
                    "name": "SDET Python (KasperskyOS)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/130080154",
                    "employer": {"id": "1057", "name": "Лаборатория Касперского"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Уверенный уровень Python, Linux, Docker (docker-compose), опыт тестирования ПО от 3 лет, интерес к кибербезопасности.",
                        "responsibility": "Функциональное/нефункциональное тестирование KasperskyOS, автоматизация контроля качества (CI/CD), разработка туллинга и тестовых стендов."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                },
                {
                    "id": "132446210",
                    "name": "Менеджер по маркетингу",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/132446210",
                    "employer": {"id": "1057", "name": "Лаборатория Касперского"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Опыт в продуктовом маркетинге, планирование и контроль маркетинговых активностей, взаимодействие с внешними командами.",
                        "responsibility": "Формирование стратегии продвижения корпоративных продуктов, адаптация позиционирования, подготовка маркетинговых материалов."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between1And3", "name": "1–3 года"},
                },
                {
                    "id": "129931795",
                    "name": "Инженер технической поддержки (NGFW)",
                    "salary": None,
                    "alternate_url": "https://hh.ru/vacancy/129931795",
                    "employer": {"id": "1057", "name": "Лаборатория Касперского"},
                    "area": {"id": "1", "name": "Москва"},
                    "snippet": {
                        "requirement": "Опыт в техподдержке/внедрении Infosec-продуктов от 2 лет, знание сетей (TCP/IP, OSI), опыт с межсетевыми экранами.",
                        "responsibility": "Экспертная поддержка по продукту Kaspersky NGFW, взаимодействие с R&D, решение сложных проблем клиентов, развитие базы знаний."
                    },
                    "schedule": {"id": "fullDay", "name": "Полный день"},
                    "experience": {"id": "between3And6", "name": "3–6 лет"},
                }
            ]
        }

        return data.get(employer_id, [])
