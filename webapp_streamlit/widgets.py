import streamlit as st
import pandas as pd

st.title("streamlit Text Input")

name = st.text_input("Enter your name")


age=st.slider("Select your age", 0, 100, 25)
st.write(f"Your age is: {age}")

options =["python", "java", "c++", "javascript"]
choice = st.selectbox("Select your favorite programming language", options)
st.write(f"you selected: {choice} ")

data = {
    "NAME": ["Alice", "Bob", "Charlie", "David"],
    "AGE": [25, 30, 35, 40],
    "CITY": ["New York", "Los Angeles", "Chicago", "Houston"]
}
df = pd.DataFrame(data)
st.write(df)

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
if uploaded_file is not None:
    df_uploaded = pd.read_csv(uploaded_file)
    st.write(df_uploaded)

if name:
    st.write(f"Hello, {name}!")