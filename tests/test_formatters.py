import pytest
from utils.formatters import preparing_data_table
from utils.exceptions import DataError


class TestFormatters:
    """Тесты форматирования"""
    
    def test_preparing_data_table_success(self):
        """Тест создания таблицы"""
        data = [
            {'country': 'USA', 'gdp': '1000.00'},
            {'country': 'China', 'gdp': '800.00'}
        ]
        
        table = preparing_data_table(data)
        
        # Проверяем основные элементы таблицы
        assert 'USA' in table
        assert 'China' in table
        assert '1000.00' in table
        assert '800.00' in table
        assert '№' in table  # Нумерация
        assert 'country' in table  # Заголовок
        assert 'gdp' in table  # Заголовок
    
    def test_preparing_data_table_empty_data(self):
        """Тест пустых данных"""
        with pytest.raises(DataError, match="Нет данных для отображения"):
            preparing_data_table([])
    
    def test_preparing_data_table_number_formatting(self):
        """Тест форматирования чисел"""
        data = [
            {'country': 'Test', 'gdp': '845.00'}
        ]
        
        table = preparing_data_table(data)
        assert '845.00' in table  # Должны сохраняться два знака