from typing import Dict, List, Any
from .base_report import ReportBase
from utils.exceptions import DataError

class AverageGDPReport(ReportBase):
    """
    Отчет "Средний ВВП по странам".
    Рассчитывает среднее арифметическое ВВП для каждой страны.
    """
    REQUIRED_COLUMNS = ['country', 'gdp']
   
    def __init__(self):
        super().__init__('Средний ВВП по странам')


    def _calculate_average(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Считает среднее значение для каждой страны.
        
        Args:
            data: Список словарей стран с экономическими показателями ВВП 
        
        Returns:
            List[Dict[str, Any]]: {страна: gdp}
        """
        result = []
     
        for country, gdps in data.items():
            average = sum(gdps) / len(gdps)
            average_rounded = round(average, 2)

            result.append({
                'country': country,
                'gdp': f'{average_rounded:.2f}'
                })
        return result

    def create_report(self, data: List[Dict[str, Any]])-> List[Dict[str, Any]]:
        """
        Основной метод создания отчёта.
        
        Args:
            data: Список строк данных из CSV
        
        Returns:
            Отсортированный список стран со средним ВВП
        """
        
        if not data:
            raise DataError(f'Ошибка: Список для отчета пуст')
        
        if not self.check_columns(data[0], self.REQUIRED_COLUMNS):
            raise DataError(f'Ошибка: данные не содержат обязательные колонки {self.REQUIRED_COLUMNS}')

        country_gdps = self.group_by_country(data, 'gdp')
        country_average_gdp = self._calculate_average(country_gdps)

        sorted_result = sorted(country_average_gdp, 
                               key=lambda x: float(x['gdp']),
                               reverse=True)

        return sorted_result
    
