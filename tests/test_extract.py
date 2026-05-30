import pandas as pd
from src.extract import extract

def test_extract_returns_df(tmp_path):
    sample_file = tmp_path/ 'sample.csv'
    sample_file.write_text("name,value\nA,10\nB,20")
    df = extract(sample_file)
    
    assert isinstance (df,pd.DataFrame)
    assert df.shape==(2,2)