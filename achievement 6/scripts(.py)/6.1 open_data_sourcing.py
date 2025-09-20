#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Converted from Jupyter Notebook: notebook.ipynb
Conversion Date: 2025-09-15T01:03:10.481Z
"""

# # Achievement 6 – Open Project  
# ## Dataset: Boat Listings  
# 
# In this notebook, I will source, clean, and explore an open dataset of boat listings.  
# The goal is to prepare the data for analysis and define research questions for further exploration.  
# 


import pandas as pd
import numpy as np

import os

# Point to your folder
folder_path = r"C:\Users\Pocah\OneDrive\Desktop\bootcamp\achievement 6"

# List files in that folder
os.listdir(folder_path)

import pandas as pd

df = pd.read_csv(r"C:\Users\Pocah\OneDrive\Desktop\bootcamp\achievement 6\boat_data.csv")

# Quick checks
print(df.shape)
df.head()

df.info()

df.isnull().sum()

df.head()

# Split currency and numeric value
df['Currency'] = df['Price'].str.split(" ").str[0]
df['Price_Value'] = df['Price'].str.split(" ").str[1]
df['Price_Value'] = pd.to_numeric(df['Price_Value'], errors='coerce')

df[['Currency', 'Price_Value']].head()

# Fill missing categorical values cleanly
df['Manufacturer'] = df['Manufacturer'].fillna("Unknown")
df['Material'] = df['Material'].fillna("Unknown")

# Drop rows missing Length or Width
df = df.dropna(subset=['Length','Width'])

df.isnull().sum()

# Clean up Location column
df['Location'] = df['Location'].str.replace("Â»", "»", regex=False)
df['Location'] = df['Location'].str.strip()

# Preview results
df['Location'].head(10)

# Replace 0 with NaN and drop missing years
df['Year Built'] = df['Year Built'].replace(0, pd.NA)
df = df.dropna(subset=['Year Built'])

# Convert to integer
df['Year Built'] = df['Year Built'].astype(int)

df['Year Built'].describe()

df.to_csv(r"C:\Users\Pocah\OneDrive\Desktop\bootcamp\achievement 6\boat_data_cleaned.csv", index=False)

# Descriptive statistics
df.describe(include='all')

# Most common boat types
df['Boat Type'].value_counts().head(10)

# Currencies present
df['Currency'].value_counts()

# Average number of views
df['Number of views last 7 days'].describe()