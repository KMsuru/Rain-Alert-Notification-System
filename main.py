import requests
from twilio.rest import Client

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
api_key = "YOUR_API_KEY"
account_sid = "YOUR_ACC_SID"
auth_token = "YOUR_AUTH_TOKEN"

params = {
    "lat": 43.818409,
    "lon": 7.778420,
    "appid": api_key,
    "cnt": 4
}
response = requests.get(OWM_Endpoint, params=params)
response.raise_for_status()

weather_data = response.json()["list"]

will_rain = False

for hour_data in weather_data:
    condition_code = hour_data["weather"][0]["id"]
    if condition_code < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="🌧️ It's going to rain today. Bring an umbrella ☔",
        from_ ="YOUR_TWILIO_NO",
        to ="ANOTHER-_TWILIO_VERIFIED_NUMBER"
    )
    print(message.status)