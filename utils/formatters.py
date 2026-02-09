from typing import Dict, List, Any
from tabulate import tabulate
from utils.exceptions import DataError

def preparing_data_table(data: List[Dict[str, Any]])-> str:
    """
    Форматирует данные в виде таблицы для вывода в консоль.
    Args:
        data: Данные для форматирования 
    Returns:
        str: Отформатированная таблица в виде строки
    """
    if not data:
        raise DataError(f'Нет данных для отображения.')
    
    headers = list(data[0].keys())
    table_headers = ['№'] + headers
    table_data = []
    for i, row in enumerate(data, 1):
        formatted_row = []
        formatted_row.append(str(i))
  
        for key in headers:
            value = row[key]
            formatted_row.append(value)

        table_data.append(formatted_row)
    table_str = tabulate(
        table_data,
        headers=table_headers,
        tablefmt='grid',
        stralign='left',
        numalign='right',
        disable_numparse=True
    )

    return table_str