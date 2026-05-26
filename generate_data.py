import pandas as pd
from faker import Faker
import random
import os

# Initialize Faker
fake = Faker()

def generate_dirty_data(num_rows=1000):
    data = []
    
    # Define columns
    columns = [
        "full_name", "email", "phone_number", "country", 
        "city", "job_title", "salary", "registration_date"
    ]
    
    for i in range(num_rows):
        # Generate base realistic data
        row = {
            "full_name": fake.name(),
            "email": fake.email(),
            "phone_number": fake.phone_number(),
            "country": fake.country(),
            "city": fake.city(),
            "job_title": fake.job(),
            "salary": random.randint(30000, 150000),
            "registration_date": fake.date_between(start_date='-5y', end_date='today').strftime('%Y-%m-%d')
        }
        
        # Intentionally introduce "dirt"
        
        # 1. Missing values (approx 5% chance)
        if random.random() < 0.05:
            row[random.choice(columns)] = None
            
        # 2. Inconsistent capitalization (approx 10% chance)
        if random.random() < 0.10:
            row["full_name"] = row["full_name"].upper()
        if random.random() < 0.10:
            row["city"] = row["city"].lower()
            
        # 3. Extra spaces (approx 10% chance)
        if random.random() < 0.10:
            row["full_name"] = f"  {row['full_name']}  "
            
        # 4. Invalid numeric values (approx 2% chance)
        if random.random() < 0.02:
            row["salary"] = "InvalidValue"
            
        # 5. Inconsistent date formats (approx 5% chance)
        if random.random() < 0.05:
            # Change YYYY-MM-DD to DD/MM/YYYY or MM-DD-YYYY
            dt = fake.date_between(start_date='-5y', end_date='today')
            row["registration_date"] = dt.strftime(random.choice(['%d/%m/%Y', '%m-%d-%Y']))

        data.append(row)
    
    # 6. Add duplicate rows (approx 20 duplicates)
    for _ in range(20):
        data.append(random.choice(data).copy())
        
    df = pd.DataFrame(data)
    
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    
    # Save to CSV
    output_path = os.path.join('data', 'raw_fake_data.csv')
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} rows of dirty data at {output_path}")

if __name__ == "__main__":
    generate_dirty_data(1000)
