import streamlit as st

st.title("Weather forecast for the next days")
place = st.text_input("Enter a place: ")
days = st.slider("Select the number of days to forecast", min_value=1, max_value=5,
                 help="Select the number of days to forecast (1-5)")
option = st.selectbox("Select the type of forecast", ("Temperature", "Sky"),
                      help="Select the type of forecast you want to see")
st.subheader(f"{option}  for the next {days} days in {place}")

