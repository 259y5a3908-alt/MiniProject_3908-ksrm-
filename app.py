import streamlit as st
import pandas as pd

st.title("Social Media Trend Analysis")

df = pd.read_csv("social_media_trends.csv")

st.write("Dataset Preview")
st.dataframe(df)

st.subheader("Dataset Statistics")
st.write(df.describe())
