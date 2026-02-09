from typing import Dict, List, Any
from abc import ABC, abstractmethod
from collections import defaultdict
from utils.exceptions import DataError


class ReportBase(ABC):
    """
    Абстрактный базовый класс для всех отчетов.
    Определяет общий интерфейс и вспомогательные методы.
    """
    def __init__(self, name_report: str):
        self.name_report = name_report

    @abstractmethod
    def create_report(self, data: List[Dict[str, Any]])-> List[Dict[str, Any]]:
        pass

    def check_columns(self, row: Dict[str, Any], columns: List[str]) -> bool:
        """
        Проверяет, есть ли все нужные колонки в строке данных.
        Args:
            row: Одна строка данных (словарь)
            required_columns: Список обязательных колонок
        Returns:
            bool: True если все колонки присутствуют
        """
        missing_columns = []
        for col in columns:
            if col not in row:
                missing_columns.append(col)
        
        if missing_columns:
            available = list(row.keys())
            raise DataError(
                f"Отсутствуют обязательные колонки: {missing_columns}. "
                f"Доступные колонки: {available}"
            )

        return True    
    
    def group_by_country(self, data: List[Dict[str, Any]], indicator_column: str) -> Dict[str, List[float]]:
        """
        Группирует данные по странам для одного показателя.
        Args:
            data: Список строк данных
            indicator_column: Название колонки с показателем (например, 'gdp')
        Returns:
            Dict[str, List[float]]: {страна: [значение1, значение2, ...]}
        """
        result = defaultdict(list)     
        for row in data:
            country = row['country']
            indicator_float = float(row[indicator_column])
            result[country].append(indicator_float)

        return dict(result)
    
   