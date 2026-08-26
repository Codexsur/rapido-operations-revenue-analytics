import pandas as pd
import sqlite3

def run_etl():
    print("Extracting raw trip data...")
    df = pd.read_csv('raw_rapido_trips.csv')
    df['pickup_timestamp'] = pd.to_datetime(df['pickup_timestamp'])
    
    print("Transforming and creating Star Schema...")
    
    # 1. Dim_Date
    df['date_key'] = df['pickup_timestamp'].dt.strftime('%Y%m%d').astype(int)
    dim_date = pd.DataFrame({
        'date_key': df['date_key'].unique()
    })
    dim_date['full_date'] = pd.to_datetime(dim_date['date_key'].astype(str), format='%Y%m%d')
    dim_date['year'] = dim_date['full_date'].dt.year
    dim_date['month_name'] = dim_date['full_date'].dt.month_name()
    dim_date['day_name'] = dim_date['full_date'].dt.day_name()
    dim_date['is_weekend'] = dim_date['full_date'].dt.dayofweek.isin([5, 6]).astype(int)
    
    # 2. Dim_Time
    df['hour'] = df['pickup_timestamp'].dt.hour
    dim_time = pd.DataFrame({'hour': range(24)})
    dim_time['time_bucket'] = dim_time['hour'].apply(
        lambda h: 'Morning Peak (8-11)' if 8 <= h <= 11
        else ('Evening Peak (17-21)' if 17 <= h <= 21
        else ('Late Night (22-5)' if h >= 22 or h <= 5 else 'Regular Hours'))
    )
    
    # 3. Dim_Location
    all_locs = sorted(list(set(df['pickup_location'].unique()).union(set(df['drop_location'].unique()))))
    dim_location = pd.DataFrame({
        'location_id': range(1, len(all_locs) + 1),
        'location_name': all_locs
    })
    loc_mapping = dict(zip(dim_location['location_name'], dim_location['location_id']))
    
    df['pickup_loc_id'] = df['pickup_location'].map(loc_mapping)
    df['drop_loc_id'] = df['drop_location'].map(loc_mapping)
    
    # 4. Fact_Trips
    fact_trips = df[[
        'trip_id', 'customer_id', 'driver_id', 'service_type',
        'date_key', 'hour', 'pickup_loc_id', 'drop_loc_id',
        'distance_km', 'duration_minutes', 'surge_multiplier',
        'fare_amount', 'payment_method', 'ride_status', 'customer_rating'
    ]].copy()
    
    print("Loading into Data Warehouse (rapido_dw.db) and CSV exports...")
    conn = sqlite3.connect('rapido_dw.db')
    
    dim_date.to_sql('dim_date', conn, if_exists='replace', index=False)
    dim_time.to_sql('dim_time', conn, if_exists='replace', index=False)
    dim_location.to_sql('dim_location', conn, if_exists='replace', index=False)
    fact_trips.to_sql('fact_trips', conn, if_exists='replace', index=False)
    
    fact_trips.to_csv('fact_trips.csv', index=False)
    dim_date.to_csv('dim_date.csv', index=False)
    dim_time.to_csv('dim_time.csv', index=False)
    dim_location.to_csv('dim_location.csv', index=False)
    
    conn.close()
    print("ETL complete! Database 'rapido_dw.db' and star schema CSV files are ready.")

if __name__ == '__main__':
    run_etl()