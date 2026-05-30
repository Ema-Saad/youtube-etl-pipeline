import pandas as pd
import logging

logger = logging.getLogger(__name__)
def extract(file_path):
    logger.info('Starting data extraction')
    try:
        df = pd.read_csv(file_path, encoding='latin1')
        logger.info(f'Extracted df with shape {df.shape}')
        return df
    except FileNotFoundError:
        logger.exception(f'file not founded {file_path}')
        raise
    except Exception:
        logger.exception('Unexpected error during extraction')
        raise