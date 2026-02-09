import csv
from typing import List, Dict, Any
from utils.exceptions import DataError
from utils.logger import logger



def load_file_csv(file_paths: List[str])-> List[Dict[str, Any]]:
    """
    Загрузка данных из CSV файлов
    args: 
        file_paths: Список путей к csv файлам

    return:
        Список словарей List[Dict[str:Any]]
    """
    all_data = []

    for path in file_paths:
        if not path.lower().endswith('.csv'):
            raise DataError(f'Файл {path} не является CSV файлом.')
        
        logger.info(f'Считываем данные из файла "{path}"')
        try:
            with open(path, mode='r', encoding='utf-8') as file:
                read_csv = csv.DictReader(file)

                for row in read_csv:
                    all_data.append(row)
            logger.info(f'Данные с файла {path} считаны')
        except Exception as e:
            raise DataError(f'Ошибка загрузки данных из {path}: {e}')
    return all_data

