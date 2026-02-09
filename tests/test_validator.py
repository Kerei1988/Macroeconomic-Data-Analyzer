import pytest
import tempfile
import os
from utils.validator import Validator
from utils.exceptions import ConfigError


class MockArgs:
    """Простой mock для аргументов"""
    def __init__(self, files, report):
        self.files = files
        self.report = report


class TestValidator:
    """Тесты валидатора"""
    
    def test_checking_path_file_success(self):
        """Тест существования файла"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("test")
            file_path = f.name
        
        try:
            args = MockArgs(files=[file_path], report='average-gdp')
            validator = Validator(args)
            assert validator._checking_path_file() is True
        finally:
            os.unlink(file_path)
    
    def test_checking_path_file_not_found(self):
        """Тест отсутствия файла"""
        args = MockArgs(files=['nonexistent.csv'], report='average-gdp')
        validator = Validator(args)
        
        with pytest.raises(ConfigError, match="Файл не найден"):
            validator._checking_path_file()
    
    def test_valid_file_success(self):
        """Тест что путь ведет к файлу"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("test")
            file_path = f.name
        
        try:
            args = MockArgs(files=[file_path], report='average-gdp')
            validator = Validator(args)
            assert validator._valid_file() is True
        finally:
            os.unlink(file_path)