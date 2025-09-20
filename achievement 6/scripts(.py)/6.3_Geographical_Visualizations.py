#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Converted from Jupyter Notebook: exercise_6.2.ipynb
Conversion Date: 2025-09-15T01:05:29.065Z
"""

# importing Libraries
import pandas as pd
import folium
import json
import os

os.chdir(r"C:\Users\Pocah\OneDrive\Desktop\bootcamp\achievement 6")


print("Current Working Directory:", os.getcwd())

df = pd.read_csv("boat_data_cleaned.csv")
df.head()

df.info()

df.head()

df["Country"] = df["Location"].str.split("»").str[0].str.strip()

# preview first 10 unique country names
df["Country"].unique()[:10] 

#Average price and views per country
country_stats = df.groupby("Country").agg({
    "Price_Value": "mean",
    "Number of views last 7 days": "mean"
}).reset_index()
country_stats.head()


#Load World Geojson
world_geo = "https://raw.githubusercontent.com/johan/world.geo.json/master/countries.geo.json"


#Choropleth for Price
m_price = folium.Map(location=[20, 0], zoom_start=2)

folium.Choropleth(
    geo_data=world_geo,
    data=country_stats,
    columns=["Country", "Price_Value"],
    key_on="feature.properties.name",
    fill_color="YlGnBu",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Average Boat Price"
).add_to(m_price)

m_price.save("choropleth_boat_price.html")
m_price


#Choropleth for Views
m_views = folium.Map(location=[20, 0], zoom_start=2)

folium.Choropleth(
    geo_data=world_geo,
    data=country_stats,
    columns=["Country", "Number of views last 7 days"],
    key_on="feature.properties.name",
    fill_color="PuBuGn",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Average Views (last 7 days)"
).add_to(m_views)

m_views.save("choropleth_boat_views.html")
m_views


country_corrections = {
    # Correct spellings / translations
    "Italia": "Italy",
    "Espana": "Spain",
    "Belgic": "Belgium",
    "Russian Federatio": "Russian Federation",
    "Slovak Republic": "Slovakia",
    "Croatia (Hrvatska)": "Croatia",

    # Keep valid small territories
    "Monaco": "Monaco",
    "Gibraltar": "Gibraltar",
    "Isle of Man": "Isle of Man",
    "Serbia": "Serbia",
    "French Southern Territories": "French Southern Territories",

    # Regions/lakes → map to country
    "Lake Geneva": "Switzerland",
    "Neuenburgersee": "Switzerland",
    "Lake Constance": "Switzerland",   # also borders Germany/Austria
    "Lago Maggiore": "Switzerland",    # also borders Italy
    "Tenero, lago Maggiore": "Switzerland",
    "Angera": "Italy",
    "Minuiso": "Switzerland",
    "Mallorca": "Spain",
    "Ibiza": "Spain",
    "Calanova Mallorca": "Spain",
    "Adria": "Italy",
    "Toscana": "Italy",
    "Baden Baden": "Germany",
    "Bielefeld": "Germany",
    "Bremen": "Germany",
    "Heilbronn": "Germany",
    "Stralsund": "Germany",
    "Ravensburg": "Germany",
    "Rhein": "Germany",
    "Ostsee": "Germany",
    "Nordseeküste": "Germany",
    "Travemünde": "Germany",
    "Waren Müritz": "Germany",
    "Rovinj": "Croatia",
    "Split": "Croatia",
    "Novi Vinodolski": "Croatia",
    "Izola": "Slovenia",
    "Krk": "Croatia",

    # Other European regions
    "Porto Rotondo": "Italy",
    "Angera": "Italy",
    "Faoug": "Switzerland",
    "Annecy": "France",
    "Seychelles": "Seychelles"
}


import unidecode

# make sure all values are strings first
df["Country"] = df["Country"].astype(str)

# normalize accents and strip whitespace
df["Country"] = df["Country"].apply(lambda x: unidecode.unidecode(x.strip()))

# replace bad names with corrected ones
df["Country"] = df["Country"].replace(country_corrections)


# replace 'nan' text with proper NaN
df["Country"] = df["Country"].replace("nan", pd.NA)

# drop rows where Country is missing
df = df.dropna(subset=["Country"])

#average price and average views by country
country_stats = df.groupby("Country").agg({
    "Price_Value": "mean",
    "Number of views last 7 days": "mean"
}).reset_index()
country_stats.head()

import folium

# base map
m_price = folium.Map(location=[20, 0], zoom_start=2)

# choropleth
folium.Choropleth(
    geo_data=world_geo,
    data=country_stats,
    columns=["Country", "Price_Value"],
    key_on="feature.properties.name",
    fill_color="YlGnBu",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Average Boat Price"
).add_to(m_price)

m_price.save("choropleth_boat_price.html")
m_price


#Create the Choropleth Map for Views
m_views = folium.Map(location=[20, 0], zoom_start=2)

folium.Choropleth(
    geo_data=world_geo,
    data=country_stats,
    columns=["Country", "Number of views last 7 days"],
    key_on="feature.properties.name",
    fill_color="PuBuGn",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Average Views (last 7 days)"
).add_to(m_views)

m_views.save("choropleth_boat_views.html")
m_views


m_price = folium.Map(location=[20, 0], zoom_start=2)

folium.Choropleth(
    geo_data=world_geo,
    data=country_stats,
    columns=["Country", "Price_Value"],
    key_on="feature.properties.name",
    fill_color="YlOrRd",     # GOLD → RED palette
    fill_opacity=0.8,
    line_opacity=0.3,
    legend_name="Average Boat Price"
).add_to(m_price)

m_price.save("choropleth_boat_price_gold_red.html")
m_price


# #result:
# Low values = light golden yellow
# Mid values = orange
# High values = deep red 


#export the maps as HTML
m_price.save("choropleth_boat_price.html")

m_views.save("choropleth_boat_views.html")

# Geospatial Analysis of Boat Prices and Popularity
# The choropleth of average boat prices reveals clear geographic variation. Darker shades (red tones) represent higher average prices, while lighter shades (golden tones) represent lower ones. From the visualization, countries such as Switzerland and Germany stand out with significantly higher average prices compared to countries in Southern and Eastern Europe, which tend to show lower values. This supports the research question on whether geography influences pricing — it does, with central European markets skewing toward more expensive listings.
# The choropleth of average views (last 7 days) shows a different perspective. Switzerland again appears prominent, with very high viewing activity, suggesting strong interest in its listings. In addition, Mediterranean regions (such as Spain and Italy) show high popularity, which may be linked to tourism and seasonal demand. This provides partial answers to the research question on popularity and location: views are not evenly distributed but concentrated in specific markets.


# Insights & New Questions
# Geography clearly influences both price levels and the popularity of boat listings.
# Switzerland emerges as a high-value, high-demand market, while Mediterranean regions attract large audiences.
# 
# These findings raise new questions for further analysis:
# 1. Are higher prices driven by the presence of luxury manufacturers in Switzerland and Germany?
# 2. Does tourism activity explain the high number of views in Mediterranean countries?
# 3.Would combining price and views highlight “value-for-money” regions where boats are both affordable and popular?