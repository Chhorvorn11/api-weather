import requests

print("Wwelcome to my weater app")

city = input("Input your country: ")
url = f'https://wttr.in/{city}?format=j1'
response = requests.get(url)
if response.status_code ==200:
    print(response.text)
else:
    print("Sth went wrong")
