from src.validate import validate
from src.transform import transform
from pandera.errors import SchemaErrors
import pandas as pd
import pytest
def test_validate_success(valid_df):
    transformed_df = transform(valid_df)
    validated_df = validate(transformed_df)
    
    pd.testing.assert_frame_equal(transformed_df,validated_df,check_dtype=False)
    
def test_validate_invalid_subscribers(valid_df):
    transformed_df = transform(valid_df)
    transformed_df.loc[0,'subscribers'] = -100
    with pytest.raises(SchemaErrors):
        validate(transformed_df)
    
def test_validate_invalid_video_views(valid_df):
    transformed_df = transform(valid_df)
    transformed_df.loc[0,'video_views'] = None
    with pytest.raises(SchemaErrors):
        validate(transformed_df)
    
def test_validate_invalid_channel_age_type(valid_df):
    transformed_df = transform(valid_df)
    transformed_df['channel_age'] = transformed_df['channel_age'].astype('float')
    with pytest.raises(SchemaErrors):
        validate(transformed_df)