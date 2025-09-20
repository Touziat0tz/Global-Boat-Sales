#!/usr/bin/env python
# coding: utf-8

# #Install and Import Libraries
# I will use the `scikit-learn` library to perform linear regression.  
# Pandas and NumPy handle data, and Matplotlib/Seaborn for visualization.  

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


# #Load and Clean Data
# Here I load the boat dataset, check its structure, and clean missing values.  
# This ensures the regression analysis won’t be distorted by bad data.

# In[2]:


# Load dataset
df = pd.read_csv(r"C:\Users\Pocah\OneDrive\Desktop\bootcamp\achievement 6\boat_data_cleaned.csv")


# In[3]:


# Preview data
df.head()


# In[4]:


# Check info and missing values
df.info()
df.isnull().sum()


# #Explore Data Visually
# Scatterplots help reveal potential linear relationships between predictors and the target (`price`).  
# For example, we can test whether `boat_length` is correlated with `price`. 

# In[5]:


print(df.columns)


# In[6]:


sns.scatterplot(x="Length", y="Price_Value", data=df)
plt.title("Boat Length vs Price (Numeric Values)")
plt.show()


# # organizing column names 

# In[7]:


df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(df.columns)


# In[8]:


sns.scatterplot(x="length", y="price_value", data=df)


# #Hypothesis
# I hypothesize that boat length has a positive relationship with price.  
# In other words, longer boats tend to be more expensive.

# In[9]:


print([col for col in df.columns])


# In[10]:


df["length"] = pd.to_numeric(df["length"], errors="coerce")
df["price_value"] = pd.to_numeric(df["price_value"], errors="coerce")

# Drop rows with missing values
df = df.dropna(subset=["length", "price_value"])


# In[11]:


#Independent variable
X = df[["length"]]  


# In[12]:


#Dependent variable
y = df["price_value"] 


# In[13]:


from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# In[14]:


#regression model
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)


# In[15]:


#Visualize regression line
import matplotlib.pyplot as plt
plt.scatter(X_test, y_test, color="blue", label="Actual")
plt.plot(X_test, y_pred, color="red", linewidth=2, label="Regression Line")
plt.xlabel("Boat Length")
plt.ylabel("Price")
plt.title("Linear Regression: Boat Length vs Price")
plt.legend()
plt.show()


# In[16]:


#Evaluate performance
from sklearn.metrics import mean_squared_error, r2_score

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Mean Squared Error (MSE):", mse)
print("R-squared (R²):", r2)


# In[17]:


# Compare actual vs predicted
comparison = pd.DataFrame({"Actual": y_test, "Predicted": y_pred})
comparison.head()


# In[18]:


#Comparing Actual vs Predicted in a DataFrame
# Compare actual and predicted values
comparison = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
}).reset_index(drop=True)
comparison.head(10)  # Show first 10 rows


# ##Model Performance Interpretation
# Model Performance on Test Set
# 
# 1.The comparison table shows how close the predicted values are to the actual prices.  
# 2.If the predicted and actual prices are close, the regression line fits the data well.  
# 3.The R² score (printed earlier) tells us how much of the variation in boat prices is explained by boat length.  
# 4.A higher R² (close to 1) indicates that boat length is a strong predictor of price.  
# 5.A lower R² suggests that boat length alone does not fully explain boat prices.  
# 6.The Mean Squared Error (MSE) provides an estimate of average prediction error — smaller values mean better performance.  
# 

# ## Reflections on Data Bias
# 1. The dataset may not represent all types of boats equally. For example, if most listings are luxury yachts, the model may overestimate prices for smaller boats.  
# 2. Boat price depends on many factors beyond length (e.g., year built, width, manufacturer, material, condition, and popularity). Using only `length` as a predictor introduces bias by oversimplifying the problem.  
# 3. Data could also be region-specific (location bias). Boats from certain areas may consistently be more expensive, which would not be captured in a single-variable model.  
# 4. Overall, while the model captures a general trend between boat length and price, real-world boat pricing requires multiple predictors to avoid biased or misleading results
