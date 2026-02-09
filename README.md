📊 Макроэкономический анализатор данных
Программа для анализа CSV-файлов с экономическими данными стран. Генерирует отчеты на основе переданных данных.

✨ Возможности
Загрузка одного или нескольких CSV-файлов

Расчет среднего ВВП по странам

Сортировка результатов по убыванию ВВП

Красивый табличный вывод в консоль

🚀 Быстрый старт
Установка
bash
# Создайте виртуальное окружение
python -m venv .venv

# Активируйте (Windows)
.venv\Scripts\activate

# Установите зависимости
pip install -r requirements.txt
Использование
bash
# Базовый запуск
python main.py --files data.csv --report average-gdp

# Несколько файлов
python main.py --files economic1.csv economic2.csv --report average-gdp

# Справка по аргументам
python main.py --help
📋 Пример
Входной файл data.csv:

csv
country,year,gdp
USA,2023,1000
USA,2022,900
China,2023,800
China,2022,700
Запуск:

bash
python main.py --files data.csv --report average-gdp
Результат:

text
+----+---------+---------+
| №  | country | gdp     |
+====+=========+=========+
| 1  | USA     | 950.00  |
+----+---------+---------+
| 2  | China   | 750.00  |
+----+---------+---------+
🏗️ Структура проекта
text
project/
├── core/                    # Основная логика
│   ├── data_loader.py      # Загрузка CSV
│   ├── manage_report.py    # Управление отчетами
│   └── reports/           # Реализации отчетов
├── commands/               # Работа с аргументами
│   └── args_parser.py     # Парсинг командной строки
├── utils/                  # Вспомогательные функции
│   ├── exceptions.py      # Кастомные исключения
│   ├── formatters.py      # Форматирование вывода
│   ├── logger.py          # Логирование
│   └── validator.py       # Валидация данных
├── tests/                  # Тесты
├── main.py                # Точка входа
└── README.md              # Документация
🧪 Тестирование
bash
# Установите тестовые зависимости
pip install -r requirements-dev.txt

# Запустите все тесты
pytest

# Запустите тесты с отчетом о покрытии
pytest --cov

# Сгенерируйте HTML-отчет
pytest --cov --cov-report=html
Покрытие кода: ~90%

⚠️ Обработка ошибок
Программа обрабатывает:

Отсутствие файлов

Файлы с неправильным расширением

Отсутствие обязательных колонок в данных

Некорректные числовые значения

Неизвестные названия отчетов

🔧 Технические детали
Поддерживаемые отчеты
average-gdp — средний ВВП по странам (сортировка по убыванию)

Обязательные колонки в CSV
Для отчета average-gdp нужны:

country — название страны

gdp — значение ВВП (числовое)

Формат CSV
csv
country,year,gdp,gdp_growth,inflation,unemployment
USA,2023,25462,2.1,3.4,3.7
China,2023,17963,5.2,2.5,5.2
📄 Лицензия
MIT License

🤝 Вклад в проект
Форкните репозиторий

Создайте ветку для новой функции

Добавьте тесты

Отправьте pull request

💡 Для разработчиков
Добавление нового отчета
Создайте класс в core/reports/:

python
from .base_report import ReportBase

class NewReport(ReportBase):
    def create_report(self, data):
        # Ваша логика
        pass
Зарегистрируйте в manage_report.py:

python
REGISTERED_REPORT = {
    'average-gdp': AverageGDPReport,
    'new-report': NewReport
}

При возникновении проблем:

    Проверьте формат CSV-файла

    Убедитесь, что есть колонки country и gdp

    Проверьте права доступа к файлам

    Откройте issue в репозитории