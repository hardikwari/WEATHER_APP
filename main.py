import streamlit as st
import plotly.express as px
from backend import get_data

#Add widgets
st.title("Weather forecast for the Next Days: ")
place = st.text_input("Place: ")
days = st.slider("Forecast days: ", min_value=1, max_value=5, help = "Select the number of days to be forecasted.")
option = st.selectbox("Select desired information -", ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} days at {place}.")


#Get temperature and sky conditions from user
try:
    if place:
        filtered_data = get_data(place, days)


        #Create a temperature plot
        if option == "Temperature":
            temperatures = [i["main"]["temp"]/10 for i in filtered_data]                          # Get all 16 temperatures in a list
            dates = [i["dt_txt"] for i in filtered_data]
            figure = px.line(x=dates ,y=temperatures, labels={"x:" : "Dates", "y:" : "Temperatures (C)"})
            st.plotly_chart(figure)


        #Create sky diagram based on condition
        if option == "Sky":
            sky_conditions = [i["weather"][0]["main"] for i in filtered_data]
            print(sky_conditions)
            image_paths = [f"images/{i}.png" for i in sky_conditions]
            print(image_paths)
            st.image(image_paths, width=95)

except KeyError:
    st.subheader("You entered an invalid city name!")









