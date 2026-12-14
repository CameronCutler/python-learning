import streamlit as st
import pandas as pd
import requests


st.set_page_config(page_title="Data Explorer", layout="wide")
st.title("Data Explorer")


@st.cache_data
def fetch_data():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    response.raise_for_status()
    data = response.json()
    return pd.DataFrame(data)


df = fetch_data()

# Extract the nested city and company values into columns for analysis.
df["city"] = df["address"].apply(
    lambda address: address.get("city") if isinstance(address, dict) else None
)
df["company"] = df["company"].apply(
    lambda company: company.get("name") if isinstance(company, dict) else None
)

name_filter = st.sidebar.text_input("Filter by name")

if name_filter:
    filtered_df = df[df["name"].str.contains(name_filter, case=False, na=False)]
else:
    filtered_df = df

col1, col2, col3 = st.columns(3)
col1.metric("Total users", len(filtered_df))
col2.metric("Unique cities", filtered_df["city"].nunique())
col3.metric("Unique companies", filtered_df["company"].nunique())

st.subheader("Users")
st.dataframe(filtered_df, width="stretch")

st.subheader("Users per city")
city_counts = filtered_df["city"].value_counts().sort_values(ascending=False)
st.bar_chart(city_counts)