import streamlit as st
import pandas as pd
import numpy as np

st.title("My Deployed Streamlit App")
st.write("Hello! This app is hosted via GitHub and Streamlit Community Cloud.")

# Sample interactive widget and chart
number = st.slider("Pick a number", 1, 100, 50)
data = pd.DataFrame(np.random.randn(number, 2), columns=["x", "y"])
st.line_chart(data)
