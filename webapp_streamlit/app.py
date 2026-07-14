import streamlit as st
import pandas as pd
import numpy as np

##st.set_page_config(page_title="hello streamlit")

# title of the app
st.title("hello streamlit")
st.write("The app is running correctly. Refresh your browser if needed.")


##create a sample dataframe
df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})

##DISPLAY DATAFRAME
st.write("here is the dataframe:")
st.write(df)

##create a line chart
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c'])

st.line_chart(chart_data)
