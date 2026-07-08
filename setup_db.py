import pandas as pd
import numpy as np
import sqlite3
import re

# Load the raw Myntra CSV
df = pd.read_csv("data/myntra_raw.csv")

# Clean Column Names (Strip whitespace & convert to lowercase)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# --- DIRTY DATA FIXES ---
# 1. Clean price columns if string contains 'INR' or special characters
price_col = 'price' if 'price' in df.columns else 'discountprice_(in_rs)'
if df[price_col].dtype == object:
    df['cleaned_price'] = df[price_col].astype(str).str.replace(r'[^\d.]', '', regex=True)
    df['cleaned_price'] = pd.to_numeric(df['cleaned_price'], errors='coerce')
else:
    df['cleaned_price'] = df[price_col]

# 2. Extract Brand Name using RegEx if brand column is missing/corrupt
if 'brand' in df.columns:
    df['brand'] = df['brand'].str.strip().str.title()
else:
    df['brand'] = df['title'].str.extract(r'^([A-Za-z0-9\s]+?)\s')

# 3. Handle Gender Attributes & Standardize Categorization
if 'gender' in df.columns:
    df['gender'] = df['gender'].astype(str).str.title().str.strip()
    df['gender'] = df['gender'].replace({'Women\'S': 'Women', 'Men\'S': 'Men'})

# 4. Fill missing numeric values with median pricing per brand
df['cleaned_price'] = df.groupby('brand')['cleaned_price'].transform(lambda x: x.fillna(x.median()))
df['cleaned_price'] = df['cleaned_price'].fillna(df['cleaned_price'].median())

# Save to SQLite
conn = sqlite3.connect("myntra_fashion.db")
df.to_sql("fashion_products", conn, if_exists="replace", index=False)

print("ETL Pipeline Complete!")
print(f"Total Rows Ingested: {len(df)}")
conn.close()