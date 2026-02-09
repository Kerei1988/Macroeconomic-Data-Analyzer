import pytest
import sys
from unittest.mock import patch
from commands.args_parser import parse_arguments


class TestArgsParser:
    """Тесты для парсера аргументов командной строки"""
    
    def test_parse_arguments_success(self):
        """Тест успешного парсинга аргументов"""
        test_args = [
            'main.py',
            '--files', 'data1.csv', 'data2.csv',
            '--report', 'average-gdp'
        ]
        
        with patch.object(sys, 'argv', test_args):
            args = parse_arguments()
            
            assert args.files == ['data1.csv', 'data2.csv']
            assert args.report == 'average-gdp'
    
    def test_parse_arguments_single_file(self):
        """Тест парсинга с одним файлом"""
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
        """Тест ошибки при отсутствии --files"""
        test_args = ['main.py', '--report', 'average-gdp']
        
        with patch.object(sys, 'argv', test_args):
            with pytest.raises(SystemExit):
                parse_arguments()
    
    def test_parse_arguments_missing_report(self):
        """Тест ошибки при отсутствии --report"""
        test_args = ['main.py', '--files', 'data.csv']
        
        with patch.object(sys, 'argv', test_args):
            with pytest.raises(SystemExit):
                parse_arguments()
    
    def test_parse_arguments_help(self):
        """Тест вывода справки"""
        test_args = ['main.py', '--help']
        
        with patch.object(sys, 'argv', test_args):
            with pytest.raises(SystemExit) as exc_info:
                parse_arguments()
            
            # Код выхода 0 для --help
            assert exc_info.value.code == 0