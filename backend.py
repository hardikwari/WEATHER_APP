import requests
API_KEY = "1315423ce80e32003107137aab334d8f"

def get_data(place, forecast_days = None):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()

    filtered_data = data["list"]                        #Since the info we need is in list key of the data json api
    nr_values = 8*forecast_days                         #Since we get 40 temperatures (in fact all data points) for 5 days in the API, hence we have 8 temperatures in 1 day, hence get all the temperatures to be displayed to the user in a list.
    filtered_data = filtered_data[:nr_values]           #We don't need full list. We can reduce it based on the number of days data points we need
    return filtered_data

if __name__ == '__main__' :
    print(get_data("Meerut", forecast_days=3))
