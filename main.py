import pandas as pd
import numpy as np
import os

def clean_data():
    input_path = os.path.join('data', 'raw_fake_data.csv')
    output_path = os.path.join('data', 'cleaned_fake_data.csv')
    
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found. Run generate_data.py first.")
        return

    # Load Data
    df = pd.read_csv(input_path)
    
    # --- Before Cleaning Summary ---
    print("--- Before Cleaning ---")
    print(f"Total rows: {len(df)}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print("Null values per column:")
    print(df.isnull().sum())
    print("-" * 20)

    # 1. Remove Duplicates
    df = df.drop_duplicates()

    # 2. Trim whitespace and Normalize Capitalization
    # We apply this to all string columns
    string_cols = df.select_dtypes(include=['object']).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip()
        # Specific normalization for some columns
        if col in ['full_name', 'city', 'country', 'job_title']:
            df[col] = df[col].str.title()
        elif col == 'email':
            df[col] = df[col].str.lower()

    # 3. Handle Salary (numeric)
    # Convert to numeric, errors='coerce' will turn 'InvalidValue' into NaN
    df['salary'] = pd.to_numeric(df['salary'], errors='coerce')
    # Fill NaN salaries with the median salary
    df['salary'] = df['salary'].fillna(df['salary'].median())

    # 4. Standardize Dates
    # dayfirst=False by default, but we have mixed formats
    df['registration_date'] = pd.to_datetime(df['registration_date'], errors='coerce')
    # For rows where dates are still null after conversion, we could drop or fill
    df = df.dropna(subset=['registration_date'])

    # 5. Handle remaining Missing Values
    # Fill missing strings with 'Unknown'
    for col in string_cols:
        df[col] = df[col].replace('None', 'Unknown').replace('nan', 'Unknown')

    # 6. Standardize Column Names (e.g., snake_case is already there, but let's ensure it)
    df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]

    # --- After Cleaning Summary ---
    print("\n--- After Cleaning ---")
    print(f"Total rows: {len(df)}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print("Null values per column:")
    print(df.isnull().sum())
    print("-" * 20)

    # Save cleaned data
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path}")

if __name__ == "__main__":
    clean_data()
