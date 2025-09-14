from flask import Flask, render_template, request
import requests
from datetime import datetime

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form["city"]
        api_key = "5a80e5587b8de37cff021b9be67d149b"
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url).json()

        if response.get("cod") != 200:
            error = f"City '{city}' not found. Please check the spelling and try again."
        else:
            condition = response["weather"][0]["main"]
            temp = response["main"]["temp"]

            # Outfit logic
            if condition == "Rain":
                outfit = "Carry an umbrella and wear waterproof shoes"
            elif temp < 10:
                outfit = "Wear a warm coat, gloves, and a scarf"
            elif temp < 20:
                outfit = "Light jacket or sweater recommended"
            elif temp < 30:
                outfit = "T-shirt and jeans should be fine"
            else:
                outfit = "Stay cool—light clothes and sunglasses"

            # Reminder logic
            if condition == "Rain":
                reminder = "Leave early and carry an umbrella—rain may cause delays"
            elif temp > 35:
                reminder = "Stay hydrated and avoid direct sunlight during peak hours"
            elif temp < 10:
                reminder = "Bundle up—it’s cold outside. Consider indoor activities"
            elif condition == "Clear" and temp < 25:
                reminder = "Perfect day for a walk or outdoor plans!"
            else:
                reminder = "Check your schedule and dress comfortably"

            weather = {
                "city": city,
                "temp": temp,
                "condition": condition,
                "humidity": response["main"]["humidity"],
                "wind": response["wind"]["speed"],
                "outfit": outfit,
                "reminder": reminder
            }
    current_time = datetime.now().strftime("%A, %d %B %Y • %I:%M %p")
    return render_template("index.html", weather=weather, error=error, current_time=current_time)

if __name__ == "__main__":
    app.run(debug=True)