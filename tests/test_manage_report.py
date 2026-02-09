import pytest
from core.manage_report import ManageReport
from utils.exceptions import ConfigError


class TestManageReport:
    """Тесты менеджера отчетов"""
    
    def test_get_available_reports(self):
        """Тест получения доступных отчетов"""
        reports = ManageReport.get_available_reports()
        assert isinstance(reports, list)
        assert 'average-gdp' in reports
    
    def test_generate_report_success(self):
        """Тест генерации отчета"""
        manager = ManageReport()
        
        test_data = [
            {'country': 'USA', 'gdp': '1000'},
            {'country': 'USA', 'gdp': '900'}
        ]
        
        result = manager.generate_report(test_data, 'average-gdp')
        assert len(result) == 1
        assert result[0]['country'] == 'USA'
    
    def test_generate_report_invalid_name(self):
        """Тест неизвестного отчета"""
        manager = ManageReport()
        
        with pytest.raises(ConfigError, match="Отчет unknown неизвестен"):
            manager.generate_report([], 'unknown')