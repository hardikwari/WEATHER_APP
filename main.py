import streamlit as st
import plotly.express as px

st.title("Weather forecast for the Next Days: ")

place = st.text_input("Place: ")
days = st.slider("Forecast days: ", min_value=1, max_value=5, help = "Select the number of days to be forecasted.")
option = st.selectbox("Select desired information -", ("Temperature", "Sky"))

st.subheader(f"{option} for the next {days} days at {place}.")

def get_data(days):
    dates = ['2022-25-10','2022-26-10','2022-27-10']
    temperatures = [10,15,20]
    temperatures = [days*i for i in temperatures]
    return dates, temperatures

d, t = get_data(days)

figure = px.line(x=d ,y=t, labels={"x:" : "Dates", "y:" : "Temperatures (C)"})
st.plotly_chart(figure)