#!/usr/bin/env python
# coding: utf-8

# ##import Libraries
# I will use `scikit-learn` for clustering, `pandas`/`numpy` for handling the data, and `matplotlib`/`seaborn` for visualizations.  

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


# ##Load and Clean Data
# I load the dataset and prepare it for clustering.  
# Only numerical columns can be used, so categorical variables (like `boat_type`, `manufacturer`, etc.) will be dropped.  

# In[2]:


# Load dataset
df = pd.read_csv(r"C:\Users\Pocah\OneDrive\Desktop\bootcamp\achievement 6\boat_data_cleaned.csv")


# In[3]:


# Inspect dataset
df.info()


# In[4]:


df.head()


# ##Preparing Numerical Data
# 1. I’ll select only the numerical variables (e.g., `length`, `width`, `year_built`, `price_value`).  
# 2. Then I’ll standardize them using `StandardScaler` so all features are on the same scale.  

# In[5]:


# Select numerical columns
num_df = df.select_dtypes(include=[np.number])


# In[6]:


# Standardize data
scaler = StandardScaler()
num_scaled = scaler.fit_transform(num_df)


# In[7]:


# Convert back to DataFrame for clarity
num_scaled = pd.DataFrame(num_scaled, columns=num_df.columns)
num_scaled.head()


# ##Elbow Method to Determine Optimal k
# The elbow method helps decide the number of clusters by plotting inertia (SSE) vs k.  

# In[8]:


# Elbow method
inertia = []
k_range = range(1, 11)

for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(num_scaled)
    inertia.append(kmeans.inertia_)

plt.plot(k_range, inertia, marker="o")
plt.xlabel("Number of Clusters (k)")
plt.ylabel("Inertia (SSE)")
plt.title("Elbow Method for Optimal k")
plt.show()


# ##Choosing k
# Based on the elbow plot, I will select the value of **k** where the curve starts to “bend” (the elbow point).  
# This balances model simplicity with cluster accuracy.  

# ##Run K-Means
# I run the k-means algorithm with the chosen number of clusters and add the cluster labels back to the dataframe.  
# 

# In[9]:


# Choose k
k = 3
kmeans = KMeans(n_clusters=k, random_state=42)
df["cluster"] = kmeans.fit_predict(num_scaled)

df.head()


# ##Visualize Clusters
# Scatterplots help see how clusters are separated.  
# I’ll plot different variable pairs (e.g., `length` vs `price_value`) colored by cluster.  
# 

# In[10]:


print(df.columns)


# In[11]:


sns.scatterplot(x="Length", y="Price_Value", hue="cluster", data=df, palette="Set1")
plt.title("Clusters of Boats: Length vs Price")
plt.show()


# In[12]:


#Summarize Clusters with Descriptive Statistics
cluster_summary = df.groupby("cluster").mean(numeric_only=True)
print(cluster_summary)


# In[13]:


#Compare Distributions
df.groupby("cluster")["Price_Value"].describe()


# In[14]:


sns.boxplot(x="cluster", y="Price_Value", data=df)
plt.title("Price Distribution by Cluster")
plt.show()


# ## Cluster Interpretation
# - **Cluster 0**: Mostly small, low-priced boats. Likely entry-level or budget models.  
# - **Cluster 1**: Medium-sized boats with mid-range prices. Could represent popular family or recreational boats.  
# - **Cluster 2**: Large, high-priced boats. Likely luxury yachts or premium models.  
# 
# The clustering makes sense because boat size and price are strongly related.  
# If clusters overlap, it may indicate other factors (manufacturer, material, year built) play a role in price segmentation.  

# ##Reflect on Usefulness and Applications
# - These clusters can help in **market segmentation** (budget vs mid-range vs luxury customers).  
# - They can also guide **targeted marketing strategies** (ads for affordable boats vs high-end buyers).  
# - If further analysis is needed, I could add more variables (e.g., year built, views, width) or try multiple clustering algorithms.  

# In[15]:


# Save the clustered dataset if needed
df.to_csv("boat_data_with_clusters.csv", index=False)


# ## Final result analysis 
# 1. The k-means algorithm grouped the boats into distinct clusters based on size and price.  
# 2. These clusters help reveal hidden patterns, such as budget vs mid-range vs luxury boats.  
# 3. Descriptive statistics confirmed that larger boats typically fall into higher-priced clusters.  
# 4. However, clustering has limitations:
#   - It ignores categorical features (boat type, material, manufacturer).  
#   - Results depend heavily on scaling and the choice of k.  
#   - Some overlap between clusters suggests other features should be included.  
# 
# ##Future Use:  
# These clusters can be applied in:
# - **Customer segmentation** → targeting ads for budget vs luxury buyers.  
# - **Inventory management** → identifying high-value boats.  
# - **Market analysis** → understanding demand across price tiers.  

# In[ ]:




