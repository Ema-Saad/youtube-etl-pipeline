import pandas as pd 
from src.extract import extract 
from src.transform import transform
from src.load import load 
import yaml
import logging
from src.validate import validate

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    force=True
)

with open('config.yaml','r') as f:
    config = yaml.safe_load(f)
    input_path = config['input_path']
    output_path = config['output_path']
    
def main():
    logging.info('Starting ETL pipeline')
    try:
        df = extract(input_path)
        clean_data = transform(df)
        validated_data = validate(clean_data)
        load(validated_data,output_path)
    except Exception:
        logging.exception('Pipeline failed')
        raise

if __name__ == '__main__':
    main()