#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Install if missing


# In[2]:


# !pip install nasdaq-data-link pandas numpy matplotlib seaborn statsmodels


# In[3]:


import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from statsmodels.tsa.stattools import adfuller
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
import nasdaqdatalink
# Style
sns.set(style="whitegrid", rc={"figure.figsize": (12, 6)})


# In[4]:


# API key
nasdaqdatalink.ApiConfig.api_key = os.getenv("NASDAQ_API_KEY", "ugTyc2QimUBh9tMAQNxV")


# In[5]:


# Pull daily BTC/USD from Bitfinex
btc = nasdaqdatalink.get_table(
    "QDL/BITFINEX",
    code="BTCUSD",
    paginate=True
)

btc.head()


# In[6]:


# Keep relevant columns
df = btc[["date", "last"]].copy()
df["date"] = pd.to_datetime(df["date"])
df = df.set_index("date").sort_index()

# Subset: 2018 onwards
df_sub = df.loc["2018-01-01":].copy()
df_sub.head()


# I subsetted to data from 2018 onwards to capture recent crypto market dynamics and exclude the very early years of Bitcoin trading, which had low liquidity and extreme volatility that could bias results.

# In[7]:


#Line Chart
df_sub["last"].plot(title="BTC/USD (Bitfinex) — Closing Price")
plt.ylabel("Price (USD)")
plt.show()


# In[8]:


#STL Decomposition(annual seasonality)
stl = sm.tsa.STL(df_sub["last"], period=365, robust=True).fit()
fig = stl.plot()
fig.set_size_inches(12, 8)
plt.show()


# ##Bitcoin data is daily, so seasonality is less clear.
# ##The trend component shows long-term up and down cycles in Bitcoin’s value. The seasonal component is weak, reflecting the lack of clear calendar seasonality in crypto. Residuals capture short-term volatility.

# In[9]:


#Dickey–Fuller Test
def adf_report(series):
    result = adfuller(series.dropna(), autolag="AIC")
    return {"ADF Statistic": result[0], "p-value": result[1], "Lags": result[2], "Obs": result[3]}

adf_lvl = adf_report(df_sub["last"])
adf_lvl


# ##Null hypothesis: the series has a unit root (non-stationary). If p < 0.05, reject H₀. For BTC, the raw level series is usually non-stationary (p > 0.05).

# In[10]:


#Differencing
df_d1 = df_sub["last"].diff().dropna()
adf_d1 = adf_report(df_d1)

df_d2 = df_d1.diff().dropna()
adf_d2 = adf_report(df_d2)

{"Level": adf_lvl, "Diff 1": adf_d1, "Diff 2": adf_d2}


# ##If the first difference achieves p < 0.05, the series is stationary. If not, check the second difference.

# In[11]:


#Plot Differenced Series
fig, axes = plt.subplots(3, 1, figsize=(12, 9), sharex=True)
df_sub["last"].plot(ax=axes[0], title="Level")
df_d1.plot(ax=axes[1], title="1st Difference")
df_d2.plot(ax=axes[2], title="2nd Difference")
plt.tight_layout()
plt.show()


# In[12]:


#Autocorrelation(ACF)
plot_acf(df_d1.dropna(), lags=50)
plt.title("ACF — 1st Difference BTC/USD")
plt.show()


# In[13]:


#Autocorrelation(PACF)
plot_pacf(df_d1.dropna(), lags=50, method="ywm")
plt.title("PACF — 1st Difference BTC/USD")
plt.show()


# ##The ACF and PACF plots provide guidance for ARIMA model selection. For BTC, the autocorrelation tends to decay slowly, suggesting ARIMA(p,1,q) structures with moderate lags.

# In[ ]:




