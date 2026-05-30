import pandas as pd 
import logging
from pathlib import Path

logger = logging.getLogger(__name__)
def load(df,file_path):
    logger.info("Starting load process")
    file_path = Path(file_path)
    try:
        if file_path.suffix =='.parquet':
            df.to_parquet(file_path, index= False)
            logger.info("Data saved successfully")
        
        elif file_path.suffix == '.csv':
            df.to_csv(file_path, index= False)
            logger.info("Data saved successfully")
            
        else:
            raise ValueError("file path must end with .parquet or .csv")
        
    except Exception:
        logger.exception('Load step failed')
        raise