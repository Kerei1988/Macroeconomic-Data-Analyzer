#!/usr/bin/env python3
"""
Скрипт для запуска всех тестов и генерации отчетов о покрытии.
"""

import subprocess
import sys
import os


def run_tests():
    """Запуск тестов с различными опциями."""
    
    print("=" * 60)
    print("ЗАПУСК ТЕСТОВ ДЛЯ ПРОЕКТА 'АНАЛИЗ МАКРОЭКОНОМИЧЕСКИХ ДАННЫХ'")
    print("=" * 60)
    
    # Определяем команды для pytest
    commands = [
        # Базовая проверка
        ["pytest", "-v", "--tb=short"],
        
        # Тесты с покрытием
        ["pytest", "--cov=core", "--cov=utils", "--cov=commands", 
         "--cov-report=term-missing", "--cov-report=html"],
        
        # Проверка минимального покрытия
        ["pytest", "--cov=core", "--cov=utils", "--cov=commands", 
         "--cov-fail-under=80"],
    ]
    
    for i, cmd in enumerate(commands, 1):
        print(f"\n{'='*60}")
        print(f"ТЕСТ {i}: {' '.join(cmd)}")
        print('='*60)
        
        result = subprocess.run(cmd)
        
        if result.returncode != 0:
            print(f"\n❌ Тест {i} завершился с ошибкой!")
            if i == len(commands):
                sys.exit(1)
        else:
            print(f"\n✅ Тест {i} пройден успешно!")
    
    print("\n" + "="*60)
    print("ВСЕ ТЕСТЫ УСПЕШНО ЗАВЕРШЕНЫ!")
    print("="*60)
    
    # Открываем отчет о покрытии в браузере
    if os.path.exists("htmlcov/index.html"):
        print("\nОтчет о покрытии доступен в htmlcov/index.html")
        if sys.platform == "win32":
            os.startfile("htmlcov/index.html")
        elif sys.platform == "darwin":
            subprocess.run(["open", "htmlcov/index.html"])
        else:
            subprocess.run(["xdg-open", "htmlcov/index.html"])


if __name__ == "__main__":
    run_tests()