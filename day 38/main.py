import requests
import os
from datetime import datetime

GENDER = "female"
WEIGHT_KG = 58
HEIGHT_CM = 160
AGE = 19

API_Key = os.environ["nix_live_1M1e3UHZ9jrJ2PQWq3J57csgvuiYA852"]
App_ID = os.environ["app_b7f2d116e35143529d193a51"]

USERNAME = "zahra"
PASSWORD = "thisismypasswordrightnow"

base_endpoint = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
sheet_endpoint = os.environ["https://api.sheety.co/d059b0f708c1908ac87fc5d387cae9c9/myWorkoutsEveryDayOfWeek/workouts"]

base_text = input("Tell me which exercises you did: ")

headers = {
    "x-app-id": App_ID,
    'x-app-key': API_Key,
}

user_params = {
    "query": base_text,
    "gender": GENDER,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE,
}

response = requests.post(url=base_endpoint, json=user_params, headers=headers)
result = response.json()

today_date = datetime.now().strftime("%Y-%m-%d")
now_time = datetime.now().strftime("%H:%M:%S")

base_headers = {
    "Authorization": f"Basic {os.environ[USERNAME]}:{os.environ[PASSWORD]}"
}

for exercise in result["exercises"]:
    sheet_input = {
        "workout": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"],
        }
    }

    sheet_response = requests.post(
        sheet_endpoint, 
        json=sheet_input,
        auth=(
            USERNAME,
            PASSWORD
        )
    )
    
    sheet_response = requests.post(sheet_endpoint, json=sheet_input, headers=base_headers)
    print(sheet_response.text)

