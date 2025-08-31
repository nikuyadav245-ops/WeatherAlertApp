from flask import Flask, render_template, request, jsonify
import requests
from twilio.rest import Client

app = Flask(__name__)

# OpenWeather API Key
OPENWEATHER_API_KEY = "a50ac99076059dcc54b9242c8bf06250"

# Twilio credentials
TWILIO_SID = "ACaaa32a97d23623132e268eea00330a00"
TWILIO_AUTH_TOKEN = "841396761a10db30dd65e8f44a26f2a0"
TWILIO_PHONE = "+18777804236"
MY_PHONE = "+917666996475"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/check_weather", methods=["POST"])
def check_weather():
    data = request.json
    lat = data.get("lat")
    lon = data.get("lon")

    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={"a50ac99076059dcc54b9242c8bf06250"}&units=metric"
    response = requests.get(url)
    weather_data = response.json()

    if weather_data.get("cod") != 200:
        return jsonify({"error": "Weather data not found"}), 400

    weather = weather_data["weather"][0]["main"]
    temp = weather_data["main"]["temp"]
    city = weather_data["name"]

    result = {
        "city": city,
        "temp": temp,
        "weather": weather
    }

    # If rain → send SMS
    if "rain" in weather.lower():
        alert_message = f"🌧 Carry an umbrella! It may rain in {city}."
        send_sms(alert_message)
        result["alert"] = alert_message

    return jsonify(result)

def send_sms(message):
    client = Client(TWILIO_SID = "ACaaa32a97d23623132e268eea00330a00"
, TWILIO_AUTH_TOKEN = "841396761a10db30dd65e8f44a26f2a0"
)
    client.messages.create(
        body=message,
        from_="+18777804236",
        to="+917666996475"
    )

if __name__ == "__main__":
    app.run(debug=True)
