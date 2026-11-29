import streamlit as st
import plotly.express as px
from backend import get_data

# Add title, text input, slider, and selectbox to the Streamlit app
st.title("Weather forecast for the next days")
place = st.text_input("Enter a place: ")
days = st.slider("Select the number of days to forecast", min_value=1, max_value=5,
                 help="Select the number of days to forecast (1-5)")
option = st.selectbox("Select the type of forecast", ("Temperature", "Sky"),
                      help="Select the type of forecast you want to see")
st.subheader(f"{option}  for the next {days} days in {place}")

if place:
    # get the data from the backend
    try:
        filtered_data = get_data(place, days)
    except RuntimeError as e:
        st.error(str(e))
        st.stop()

    if not filtered_data:
        st.error("No forecast data available for the given place. Please check the location name.")
    else:
        if option == "Temperature":
            temperatures = [dict["main"]["temp"] for dict in filtered_data]
            dates = [dict["dt_txt"] for dict in filtered_data]
            # Create a line chart using Plotly
            figure = px.line(x=dates, y=temperatures, labels={"x": "Dates", "y": "Temperatures (°C)"})
            st.plotly_chart(figure)

        if option == "Sky":
            images = {"Clear": "images/clear.png", "Clouds": "images/cloud.png", "Rain": "images/rain.png",
                      "Snow": "images/snow.png"}
            sky_conditions = [dict["weather"][0]["main"] for dict in filtered_data]
            # Fall back to the cloud icon for conditions without a dedicated
            # image (Drizzle, Thunderstorm, Mist, ...) instead of crashing.
            image_paths = [images.get(condition, "images/cloud.png")
                           for condition in sky_conditions]
            st.image(image_paths, width=100)
