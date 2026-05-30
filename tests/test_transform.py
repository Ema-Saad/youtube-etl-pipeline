import pandas as pd
from src.transform import transform

def test_transform_original_df_unchanged(valid_df):
    original_df = valid_df.copy()
    transformed_df = transform(valid_df)
    pd.testing.assert_frame_equal(original_df,valid_df)
    
def test_transform_col_names(valid_df):
    result = transform(valid_df)
    assert 'video_views' in result.columns
    assert "created_month" in result.columns
    assert "created_year" in result.columns
    assert "created_date" in result.columns
    assert "subscribers" in result.columns
    
def test_transform_month_map(valid_df):
    df = transform(valid_df)
    assert df['created_month'].iloc[0] == 1
    
def test_transform_duplicates_removal(valid_df):
    pd.concat([valid_df,valid_df],ignore_index=True)
    df = transform(valid_df)
    assert df.duplicated().sum()==0
    
def test_transform_drop_unnecessry_columns(valid_df):
    df = transform(valid_df)
    assert 'latitude'  not in df.columns
    assert 'longitude'  not in df.columns
    
def test_transform_create_features(valid_df):
    df = transform(valid_df)
    assert 'channel_age' in df.columns
    assert 'views_per_subscriber' in df.columns
# transform() removes rows containing missing values in created_date or its source date components
def test_transform_drops_invalid_data(valid_df):
    df = valid_df.copy()
    df.loc[0,'Created Year'] = None
    transformed_df = transform(df)
    assert transformed_df.empty