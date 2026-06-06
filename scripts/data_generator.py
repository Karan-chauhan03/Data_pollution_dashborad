import pandas as pd
from faker import Faker
import random
import os
from datetime import datetime, timedelta

def generate_data(num_records=1000):
    fake = Faker()
    data = []
    
    regions = ['North', 'South', 'East', 'West', 'Central']
    categories = ['Electronics', 'Furniture', 'Office Supplies', 'Clothing']
    
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        order_date = start_date + timedelta(days=random.randint(0, 500))
        region = random.choice(regions)
        category = random.choice(categories)
        product_name = f"{category} Product {random.randint(1, 50)}"
        sales = round(random.uniform(10, 1000), 2)
        quantity = random.randint(1, 10)
        profit = round(sales * random.uniform(0.05, 0.3), 2)
        customer_name = fake.name()
        
        data.append([
            order_date, customer_name, region, category, product_name, sales, quantity, profit
        ])
        
    df = pd.DataFrame(data, columns=['order_date', 'customer_name', 'region', 'category', 'product_name', 'sales', 'quantity', 'profit'])
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/sales_data.csv', index=False)
    print(f"Generated {num_records} records in data/sales_data.csv")

if __name__ == "__main__":
    generate_data(2000)
