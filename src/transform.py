import pandas as pd
import logging
logger = logging.getLogger(__name__)
def transform(df):
    
    logger.info("Starting transformation")
    
    # create copy to keep the original data untouched
    raw_data = df.copy()
    
    # Keep column names consistent for further work
    raw_data.columns = [col.lower().replace(' ', '_') for col in raw_data.columns]
    
    #rename column
    raw_data = raw_data.rename(columns = {'created_date':'created_day'})
        
    # fix data_types
    raw_data['created_year'] = raw_data['created_year'].astype('Int64')
    
    raw_data['created_month'] = raw_data['created_month'].str.strip().str.capitalize().str[:3]
    month_map ={
        'Jan': 1,
        'Feb': 2,
        'Mar': 3,
        'Apr': 4,
        'May': 5,
        'Jun': 6,
        'Jul': 7,
        'Aug': 8,
        'Sep': 9,
        'Oct': 10,
        'Nov': 11,
        'Dec': 12
    }
    raw_data['created_month'] = raw_data['created_month'].map(month_map)
    
    raw_data['video_views'] = raw_data['video_views'].astype('int64')
    
    # Replace missing values in categorical data 
    cat_columns = raw_data.select_dtypes(include='object').columns
    raw_data[cat_columns] = raw_data[cat_columns].fillna("Unknown")
    
    # drop nulls in created_year, created_date,created_month
    raw_data = raw_data.dropna(subset=['created_year','created_month','created_day'])
    
    # create new features
    raw_data['channel_age'] = pd.Timestamp.now().year - raw_data['created_year']
    
    raw_data['views_per_subscriber'] = (
    raw_data['video_views'] / raw_data['subscribers'].replace(0,pd.NA))
    
    raw_data['created_date'] = pd.to_datetime(
        {
            'year': raw_data['created_year'],
            'month': raw_data['created_month'],
            'day': raw_data['created_day']
        },
        errors ='coerce'
    )
    # drop na from created date
    raw_data = raw_data.dropna(subset=['created_date'])
    
    # Check if df contains duplicates 
    num_duplicates = raw_data.duplicated().sum()
    logger.info(f'{num_duplicates} duplicate rows have been found')
    
    # drop duplicate values    
    raw_data = raw_data.drop_duplicates()
    
    # drop unnecessry columns
    raw_data = raw_data.drop(columns=['latitude','longitude'],errors='ignore')
    
    logger.info(
    f"Transformation completed successfully. Final rows: {len(raw_data)}")
    
    return raw_data
    
    
    
    
    
    
    
    