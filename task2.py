import pandas as pd
import numpy as np

# 1. Load Data
df = pd.read_csv('DSSI_Dataset.csv')

# 2. Cleaning Timestamps
df['Order_Timestamp'] = pd.to_datetime(df['Order_Timestamp'], errors='coerce')
df = df.dropna(subset=['Order_Timestamp']) # Drop rows where time is unknown

# 3. Feature Creation
df['Order_Hour'] = df['Order_Timestamp'].dt.hour
df['Order_Day'] = df['Order_Timestamp'].dt.day_name()
# Define Peak Hours (Example: 6 PM to 10 PM)
df['Is_Peak_Hour'] = df['Order_Hour'].between(18, 22).astype(int)

# 4. Standardizing Categorical Data
# Example for Payment_Method or Store_ID
if 'Payment_Method' in df.columns:
    df['Payment_Method'] = df['Payment_Method'].str.strip().str.upper()

# 5. Handling Missing Values
df['Order_Value'] = df['Order_Value'].fillna(df['Order_Value'].median())