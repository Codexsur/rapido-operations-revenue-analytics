import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

n_records = 10000

services = ['Bike-Taxi', 'Auto', 'Cab-Economy']
locations = ['Indiranagar', 'Koramangala', 'HSR Layout', 'Whitefield', 'Electronic City', 'MG Road', 'BTM Layout']
payment_methods = ['UPI', 'Rapido Wallet', 'Cash', 'Credit Card']
ride_status = ['Completed', 'Cancelled by Driver', 'Cancelled by Customer', 'Driver Not Found']

start_date = datetime(2026, 1, 1)

data = []
for i in range(n_records):
    pickup_time = start_date + timedelta(
        days=random.randint(0, 90),
        hours=random.choices(range(24), weights=[1,1,1,1,2,4,8,10,9,7,6,6,7,7,8,9,10,11,10,8,6,4,3,2])[0],
        minutes=random.randint(0, 59)
    )
    pickup_loc = random.choice(locations)
    drop_loc = random.choice([l for l in locations if l != pickup_loc])
    service = random.choices(services, weights=[0.65, 0.25, 0.10])[0]
    
    distance_km = round(random.uniform(1.5, 18.0), 2)
    duration_min = round(distance_km * random.uniform(2.5, 4.2) + random.randint(2, 8), 1)
    
    status = random.choices(ride_status, weights=[0.75, 0.10, 0.10, 0.05])[0]
    
    base_fare = 20 if service == 'Bike-Taxi' else (35 if service == 'Auto' else 60)
    per_km_rate = 9 if service == 'Bike-Taxi' else (14 if service == 'Auto' else 20)
    
    surge = round(random.choice([1.0, 1.0, 1.2, 1.5, 1.8]), 1) if pickup_time.hour in [8, 9, 10, 17, 18, 19, 20] else 1.0
    
    fare_amount = round((base_fare + (distance_km * per_km_rate) + (duration_min * 0.5)) * surge, 2) if status == 'Completed' else 0.0
    
    data.append({
        'trip_id': f'RAP_{100000 + i}',
        'customer_id': f'CUST_{random.randint(1000, 4000)}',
        'driver_id': f'CAPTAIN_{random.randint(100, 800)}',
        'service_type': service,
        'pickup_location': pickup_loc,
        'drop_location': drop_loc,
        'pickup_timestamp': pickup_time,
        'distance_km': distance_km,
        'duration_minutes': duration_min if status == 'Completed' else None,
        'surge_multiplier': surge,
        'fare_amount': fare_amount,
        'payment_method': random.choice(payment_methods) if status == 'Completed' else None,
        'ride_status': status,
        'customer_rating': random.choices([5, 4, 3, 2, 1], weights=[0.6, 0.25, 0.08, 0.04, 0.03])[0] if status == 'Completed' else None
    })

df = pd.DataFrame(data)
df.to_csv('raw_rapido_trips.csv', index=False)
print("Raw data generated successfully: raw_rapido_trips.csv")