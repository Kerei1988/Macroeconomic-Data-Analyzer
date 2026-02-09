from .reports.base_report import ReportBase
from typing import List, Dict, Any, Type
from .reports.average_gdp_report import AverageGDPReport
from utils.exceptions import ConfigError
from utils.logger import logger


class ManageReport:
    """
    Менеджер отчетов.
    Регистрирует доступные отчеты и создает их экземпляры.
    """
    REGISTERED_REPORT: Dict[str, Type[ReportBase]] = {'average-gdp': AverageGDPReport}

    @classmethod
    def get_available_reports(cls) -> List[str]:
        """Возвращает список доступных отчетов"""
        return list(cls.REGISTERED_REPORT.keys())
    
    @classmethod
    def is_report_available(cls, report_name: str) -> bool:
        """Проверяет, доступен ли отчет"""
        return report_name in cls.REGISTERED_REPORT
    
    def _get_report(self, name_report: str) -> ReportBase:
        """
        Создаёт и возвращает экземпляр отчёта по его имени. 
        Args:
            report_name: Название отчёта
        
        Returns:
            ReportBase: Экземпляр отчёта
        """
        if not self.is_report_available(name_report):
            available_reports = ', '.join(self.get_available_reports())
            raise ConfigError(
            f'Отчет {name_report} неизвестен. Доступные отчеты: {available_reports}'
            )
        registered_report = self.REGISTERED_REPORT[name_report]
        logger.info(f'✅ Найден отчет: {name_report}')     
        return registered_report
    
    def generate_report(self, data: List[Dict[str, Any]], name_report: str) -> List[Dict[str, Any]]:
        """
        Генерирует отчет по имени.
        args:
            data: Данный из CSV файла
            name_report: Название отчета
        return: 
            Отсортированный список стран со средним ВВП
    
        """
        requested_report = self._get_report(name_report)
        object_requested_report = requested_report()
        result = object_requested_report.create_report(data)
        return result

