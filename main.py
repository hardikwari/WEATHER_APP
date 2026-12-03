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
            temperatures = [i["main"]["temp"]/10 for i in filtered_data]                          #Since temperature is stored in 'temp' key of the 'main' dictionary, which itself is a key of the 'list'
            dates = [i["dt_txt"] for i in filtered_data]                                          #Get the dates of the temperature points from dt_txt key of the 'list' dictionary
            figure = px.line(x=dates ,y=temperatures, labels={"x:" : "Dates", "y:" : "Temperatures (C)"})
            st.plotly_chart(figure)


        #Create sky diagram based on condition
        if option == "Sky":
            sky_conditions = [i["weather"][0]["main"] for i in filtered_data]                     #Sky conditions are stored as the value in first element of a list in the 'main' key of the 'weather' dictionary, which itself is a key of the 'list'
            image_paths = [f"images/{i}.png" for i in sky_conditions]                             #Create a list containing paths of all the images of sky conditions to be displayed to user
            st.image(image_paths, width=95)                                                       #Pass the entire list to st.image, it will generate the required images horizontally

except KeyError:
    st.subheader("You entered an invalid city name!")









