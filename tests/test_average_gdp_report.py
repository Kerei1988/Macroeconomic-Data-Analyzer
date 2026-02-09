import pytest
import sys
from unittest.mock import patch
from commands.args_parser import parse_arguments


class TestArgsParser:
    """Тесты парсера аргументов"""
    
    def test_parse_arguments_success(self):
        """Тест успешного парсинга"""
        test_args = [
            'main.py',
            '--files', 'data.csv',
            '--report', 'average-gdp'
        ]
        
        with patch.object(sys, 'argv', test_args):
            args = parse_arguments()
            assert args.files == ['data.csv']
            assert args.report == 'average-gdp'
    
    def test_parse_arguments_missing_files(self):
        """Тест отсутствия обязательного --files"""
        test_args = ['main.py', '--report', 'average-gdp']
        
        with patch.object(sys, 'argv', test_args):
            with pytest.raises(SystemExit):
                parse_arguments()