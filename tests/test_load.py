from src.load import load 
import pytest
import pandas as pd


def test_load_create_csv(tmp_path,valid_df):
    output_path = tmp_path / 'clean_data.csv'    
    load(valid_df,output_path)
    assert output_path.exists()
    
def test_load_create_parquet(tmp_path,valid_df):
    output_path = tmp_path / 'clean_data.parquet'
    load(valid_df,output_path)
    assert output_path.exists()

def test_load_with_invalid_extention(tmp_path,valid_df):
    output_path = tmp_path / 'clean_data.parquete'
    with pytest.raises(ValueError):
        load(valid_df,output_path)

    