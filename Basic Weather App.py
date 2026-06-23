import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO


# OpenWeather API Key
API_KEY = "2828c2d7c0ea53cb74cfcfaa30dbc5a2"

unit = "metric"


# ---------------- WEATHER FUNCTION ----------------

def get_weather():

    city = city_entry.get()


    if city == "":

        messagebox.showerror(
            "Error",
            "Please enter city name"
        )

        return


    try:

        url = (
            f"https://api.openweathermap.org/data/2.5/weather?"
            f"q={city}&appid={API_KEY}&units={unit}"
        )


        response = requests.get(
            url,
            timeout=5
        )


        data = response.json()



        if response.status_code != 200:

            messagebox.showerror(
                "Error",
                "City not found or invalid API key"
            )

            return



        temperature = data["main"]["temp"]

        humidity = data["main"]["humidity"]

        condition = data["weather"][0]["description"]

        wind = data["wind"]["speed"]



        if unit == "metric":

            temp_text = f"{temperature} °C"

        else:

            temp_text = f"{temperature} °F"



        result_label.config(
            text=
            f"""
City: {city}

Temperature: {temp_text}

Humidity: {humidity} %

Condition: {condition}

Wind Speed: {wind} m/s
"""
        )


        # Weather Icon

        icon_code = data["weather"][0]["icon"]

        icon_url = (
            f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
        )


        icon_response = requests.get(icon_url)

        img = Image.open(
            BytesIO(icon_response.content)
        )

        img = img.resize((80,80))


        icon_image = ImageTk.PhotoImage(img)

        icon_label.config(
            image=icon_image
        )

        icon_label.image = icon_image



    except requests.exceptions.Timeout:

        messagebox.showerror(
            "Error",
            "Network timeout"
        )


    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )



# ---------------- UNIT CHANGE ----------------

def change_unit():

    global unit


    if unit == "metric":

        unit = "imperial"

        unit_button.config(
            text="Switch to Celsius"
        )


    else:

        unit = "metric"

        unit_button.config(
            text="Switch to Fahrenheit"
        )


# ---------------- GUI ----------------


window = tk.Tk()

window.title(
    "Weather Application"
)

window.geometry(
    "450x550"
)



title = tk.Label(
    window,
    text="Weather App",
    font=("Arial",22)
)

title.pack(
    pady=10
)



tk.Label(
    window,
    text="Enter City Name"
).pack()



city_entry = tk.Entry(
    window,
    width=30,
    font=("Arial",12)
)

city_entry.pack(
    pady=5
)



tk.Button(
    window,
    text="Get Weather",
    command=get_weather
).pack(
    pady=10
)



unit_button = tk.Button(
    window,
    text="Switch to Fahrenheit",
    command=change_unit
)

unit_button.pack()



icon_label = tk.Label(window)

icon_label.pack(
    pady=10
)



result_label = tk.Label(
    window,
    text="Weather Information",
    font=("Arial",12),
    justify="left"
)

result_label.pack(
    pady=10
)



window.mainloop()