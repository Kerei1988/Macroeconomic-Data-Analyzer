import argparse
from core.manage_report import ManageReport


def parse_arguments():
    """
    Парсинг аргументов командной строки.
    
    Возвращает:
        Namespace: Объект с распарсенными аргументами
    
    Поддерживаемые аргументы:
        --files: Список путей к CSV файлам
        --report: Название отчета для генерации
    """
    
    parser = argparse.ArgumentParser(description="Загружает CSV файлы и генерирует экономические отчёты")   
    available_reports = ManageReport.get_available_reports()
    
    parser.add_argument(
        '--files',
        nargs='+', 
        required=True, 
        help='Путь к CSV-файлу'
        )

    parser.add_argument(
        '--report',
        required=True,
        help=f'Название отчета (доступны: {", ".join(available_reports)})'
        )
    
    args = parser.parse_args()

    return args
