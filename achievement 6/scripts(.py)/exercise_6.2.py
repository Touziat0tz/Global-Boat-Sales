#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Converted from Jupyter Notebook: 6.1 open_data_sourcing.ipynb
Conversion Date: 2025-09-15T01:04:35.489Z
"""

# Core libraries
import pandas as pd
import numpy as np


# Visualization libraries
import matplotlib.pyplot as plt
import seaborn as sns

import seaborn as sns
sns.set_theme()

%matplotlib inline
sns.set_theme(style="whitegrid")

plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.labelsize"] = 12

df = pd.read_csv(r"C:\Users\Pocah\OneDrive\Desktop\bootcamp\achievement 6\boat_data_cleaned.csv")


df.head()

#Correlation Matrix Heatmap
plt.figure(figsize=(10, 6))
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", cbar=True)
plt.title("Correlation Matrix Heatmap")
plt.show()

#Find strongest correlations (exclude self-correlations)
top_corr=(
    corr. unstack()
    .sort_values(ascending=False)
    .drop_duplicates()
)
top_corr = top_corr[top_corr < 1] 
print("\nTop Correlated Variable Pairs:\n", top_corr.head(5))

#Scatterplot for the strongest pair
if not top_corr.empty:
    strongest_pair = top_corr.index[0] 
    var1, var2 = strongest_pair
    plt.figure(figsize=(8, 5))
    sns.scatterplot(x=df[var1], y=df[var2], alpha=0.6)
    plt.title(f"Scatterplot: {var1} vs {var2}")
    plt.show()

#Pairplot of the dataset 
sns.pairplot(df, diag_kind="kde", corner=True)
plt.show()

# #Numeric distributions (diagonal):
# Some variables are normally distributed (e.g., Length, Width), while others are skewed (e.g., Price_Value, which likely has a right tail with a few very expensive boats).
# Relationships (off-diagonal):
# Boat size variables cluster strongly together.
# Year Built shows weaker correlations, but newer boats may still impact price when analyzed further.


print("\nTop Correlated Variable Pairs:\n", top_corr.head(5))


# #Discussion: Interpreting Correlations in boat_data.
# From the correlation matrix, the strongest relationships in the dataset are:
# 
# Width vs Length (r = 0.87)
# This is a very strong positive correlation.
# Interpretation: Boats that are longer tend to be wider as well. This relationship reflects logical design constraints — larger boats scale proportionally in both length and width.
# 
# Price_Value vs Length (r = 0.54)
# This is a moderate positive correlation.
# Interpretation: Longer boats generally have higher price values. While length contributes to cost, other features (e.g., age, brand, condition, amenities) also influence price, which explains why the correlation is not stronger.
# 
# Width vs Price_Value (r = 0.50)
# This is another moderate positive correlation.
# Interpretation: Wider boats are typically more expensive. Wider hulls may provide more space and stability, contributing to higher overall value.
# 
# Summary:
# 
# 1. Boat dimensions (Length & Width) are strongly interrelated.
# 2. Both dimensions show moderate correlations with Price_Value, suggesting that size is an important — but not exclusive — driver of boat price.
# 3. Other factors like Year Built, engine specs, and brand reputation may explain additional variation in price beyond size.


import pandas as pd

# Load dataset first
df = pd.read_csv(r"C:\Users\Pocah\OneDrive\Desktop\bootcamp\achievement 6\boat_data_cleaned.csv")
print(df.shape)
df.head()


# Identify categorical columns
cat_cols = ["Boat Type", "Manufacturer", "Type", "Material", "Location", "Currency"]

for col in cat_cols:
    print(f"\nColumn: {col}")
    print("Unique categories:", df[col].nunique())
    print("Sample categories:", df[col].unique()[:10])