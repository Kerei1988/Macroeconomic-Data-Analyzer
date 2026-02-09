import pytest
import csv
import tempfile
import os
from core.data_loader import load_file_csv
from utils.exceptions import DataError


class TestDataLoader:
    """Тесты загрузчика CSV данных"""
    
    def test_load_csv_success(self):
        """Простейший тест загрузки CSV"""
        # Создаем временный файл
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("country,year,gdp\nUSA,2023,1000\nChina,2023,800")
            file_path = f.name
        
        try:
            result = load_file_csv([file_path])
            assert len(result) == 2
            assert result[0]['country'] == 'USA'
            assert result[1]['country'] == 'China'
        finally:
            os.unlink(file_path)
    
    def test_load_csv_not_csv_extension(self):
        """Тест на не-CSV файл"""
        with pytest.raises(DataError, match="не является CSV файлом"):
            load_file_csv(['data.txt'])
    
    def test_load_csv_empty_file(self):
        """Тест пустого CSV файла"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("country,gdp\n")  # Только заголовок
            file_path = f.name
        
        try:
            result = load_file_csv([file_path])
            assert len(result) == 0
        finally:
            os.unlink(file_path)
    
    def test_load_csv_multiple_files(self):
        """Тест загрузки нескольких файлов"""
        files = []
        try:
            # Создаем 2 файла
            for i in range(2):
                with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
                    f.write(f"country,gdp\nCountry{i},{100*(i+1)}")
                    files.append(f.name)
            
            result = load_file_csv(files)
            assert len(result) == 2
        finally:
            for file in files:
                if os.path.exists(file):
                    os.unlink(file)