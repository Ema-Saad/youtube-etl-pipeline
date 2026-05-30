import pytest
import pandas as pd
@pytest.fixture
def valid_df():
    return pd.DataFrame({
        "Created Year": [2020],
        "Created Month": ["Jan"],
        "Created Date": [1],
        "Video Views": [1000],
        "Subscribers": [100],
        "Latitude": [30.0],
        "Longitude": [31.0]
    })