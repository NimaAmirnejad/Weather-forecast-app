import streamlit as st
import plotly.express as px
from backend import get_data

st.title("Weather forecast for the next days")
place = st.text_input("Enter a place: ")
days = st.slider("Select the number of days to forecast", min_value=1, max_value=5,
                 help="Select the number of days to forecast (1-5)")
option = st.selectbox("Select the type of forecast", ("Temperature", "Sky"),
                      help="Select the type of forecast you want to see")
st.subheader(f"{option}  for the next {days} days in {place}")

d, t = get_data(place, days, option)

figure = px.line(x=d, y=t, labels={"x": "Dates", "y": "Temperatures (°C)"})
st.plotly_chart(figure)