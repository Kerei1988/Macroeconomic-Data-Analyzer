

class ReportError(Exception):
    """Базовая ошибка генератора отчетов"""
    pass


class DataError(ReportError):
    """Ошибка в данных (CSV файлы)"""
    pass


class ConfigError(ReportError):
    """Ошибка в конфигурации/аргументах"""
    pass