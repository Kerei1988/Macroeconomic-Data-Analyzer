import os
from utils.exceptions import ConfigError 
from utils.logger import logger


class Validator:
    """
    Класс для валидации входных параметров.
    Проверяет существование файлов и их корректность.
    """
    def __init__(self, args):
        self.args = args

    def __str__(self):
        return f'self.__class__.__name__(files={self.args.files},\
                                        report={self.args.report})'

    def _checking_path_file(self):
        """Проверяет существование указанных файлов"""

        for file_path in self.args.files:
            if not os.path.exists(file_path):
                raise ConfigError(f"Файл не найден - {file_path}")
        return True
    
    def _valid_file(self):
        """Проверяет, что путь ведет к файлу, а не к директории"""
        for path in self.args.files:
            if not os.path.isfile(path):
                raise ConfigError(f'Ошибка: {path} не является файлом (возможно папка)')
        return True

    def full_check(self):
        """Выполняет полную проверку всех аргументов"""
        
        logger.info('🕵️‍♂️ Запускаем валидацию аргументов...')

        self._checking_path_file()
        self._valid_file()

        logger.info("🎉 Все проверки пройдены успешно!")

        return True