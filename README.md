# Faker CSV Cleaning Project

## Project Purpose
This project demonstrates a complete data pipeline: from generating realistic but "dirty" synthetic data to cleaning and standardizing it using Python and the `pandas` library. It's designed to showcase common data cleaning techniques such as handling missing values, removing duplicates, normalizing text, and fixing data types.

## Technologies Used
- **Python 3.x**
- **Pandas**: For data manipulation and cleaning.
- **Faker**: For generating realistic synthetic data (names, emails, jobs, etc.).
- **NumPy**: Supporting numerical operations.

## How Fake Data is Generated
The `generate_data.py` script uses the `Faker` library to create a dataset of 1000+ rows. To make the cleaning process meaningful, the script intentionally introduces "dirt" into the data:
- **Missing Values**: Randomly nullifies entries across all columns.
- **Duplicates**: Replicates existing rows.
- **Inconsistent Capitalization**: Converts names to uppercase or cities to lowercase randomly.
- **Extra Spaces**: Adds leading/trailing whitespace to names.
- **Invalid Values**: Inserts "InvalidValue" strings into numeric salary columns.
- **Date Inconsistency**: Uses mixed date formats (YYYY-MM-DD, DD/MM/YYYY, MM-DD-YYYY).

## How Data Cleaning Works
The `main.py` script performs the following cleaning steps:
1. **Duplicate Removal**: Identifies and drops identical rows.
2. **Whitespace Stripping**: Trims leading and trailing spaces from all text columns.
3. **Text Normalization**: Standardizes capitalization (Title Case for names/locations, lowercase for emails).
4. **Numeric Coercion**: Converts salary data to numeric types, handling errors by converting them to NaNs and kemudian filling them with the median salary.
5. **Date Standardization**: Parses mixed date formats into a unified datetime format.
6. **Missing Value Handling**: Fills remaining nulls in text columns with "Unknown" and drops rows with invalid dates.
7. **Column Standardization**: Ensures all column names are lowercase and snake_case.

## How to Run the Project

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/faker-csv-cleaning-project.git
   cd faker-csv-cleaning-project
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate the dirty data**:
   ```bash
   python generate_data.py
   ```
   This will create `data/raw_fake_data.csv`.

4. **Clean the data**:
   ```bash
   python main.py
   ```
   This will process the raw data and save the result to `data/cleaned_fake_data.csv`, printing a summary of the changes to the console.
