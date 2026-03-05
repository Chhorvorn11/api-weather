import requests
from rich import print
print("Welcome to my weater app")

city = input("Input your country: ")
url = f'https://wttr.in/{city}?format=j1'
response = requests.get(url)
if response.status_code ==200:
    # data = response.json()
    # condition=data['current_condition'][0]['condition']
    temp_C=data['current_condition'][0]['temp_C']
    # humidity=data['current_condition'][0]['humidity']
    # wind_speed=data['current_condition'][0]['wind_speed']
    # pressure=data['current_condition'][0]['pressure']
    # uv_index=data['current_condition'][0]['uv_index']
    # visibility=data['current_condition'][0]['visibility']
    # print("[blue] Condition: ",condition)
    print("[blue] Temperature: ",temp_C)
    # print("[blue] Humidity: ",humidity)
    # print("[blue] Wind Speed: ",wind_speed)
    # print("[blue] Pressure: ",pressure)
    # print("[blue] UV Index: ",uv_index)
    # print("[blue] Visibility: ",visibility)
else:
    print("Sth went wrong")

    # print(data['current_condition'])
    # print(data['current_condition'][0]['temp_C'])
    # print(data['current_condition'][0]['humidity'])