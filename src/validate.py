import pandera.pandas as pa
from pandera.pandas import Column, Check


schema = pa.DataFrameSchema({
    "subscribers": Column(int, Check.gt(0), nullable = False),
    "video_views": Column(int, Check.ge(0), nullable=False),
    "created_date": Column("datetime64[ns]", nullable=False),
    "channel_age": Column(int, Check.ge(0), nullable=False),
    "views_per_subscriber": Column(float, nullable=True)
},
    strict= False)

def validate(df):
    return schema.validate(df,lazy=True)