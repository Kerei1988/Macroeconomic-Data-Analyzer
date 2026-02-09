from commands.args_parser import parse_arguments
from core.data_loader import load_file_csv
from utils.validator import Validator 
from core.manage_report import ManageReport
from utils.formatters import preparing_data_table
from utils.logger import logger
from utils.exceptions import DataError, ConfigError, ReportError



def main():
    """
    Основная функция приложения.
    Координирует работу всех компонентов системы.
    """
    try:
        parse_args = parse_arguments()
        logger.info(f'Запуск анализа макроэкономических данных по {parse_args.report}')

        validator = Validator(parse_args)
        if  validator.full_check():
            data = load_file_csv(parse_args.files)
            report_request = ManageReport()
            result = report_request.generate_report(data, parse_args.report)
            table_result = preparing_data_table(result)
            print(table_result)

    except DataError as e:
        logger.error(f'Ошибка: {e}')
    except ConfigError as e:
        logger.error(f'Ошибка: {e}')
    except ReportError as e:
        logger.error(f'Ошибка: {e}')
    except Exception as e:
        logger.error(f'Непредвиденная ошибка: {e}')



if __name__ == '__main__':
    main()