# 🌍 Weather App (CLI)

A simple, colorful command-line weather application built in Python. It fetches
real-time weather data from the [OpenWeatherMap](https://openweathermap.org/api)
API and displays temperature, conditions, humidity, wind speed, and more —
complete with weather emojis and colored terminal output.

---

## 📁 Project Structure

```
weather_app/
│
├── weather.py          # Main application script
├── .env                # Stores your API key (keep this secret!)
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── .gitignore          # Files/folders excluded from git
```

---

## ✨ Features

- Fetches live weather data for any city in the world
- Displays temperature (°C), "feels like" temperature, humidity, pressure, and wind speed
- Weather-condition emojis (☀️ 🌧️ ❄️ ⛈️ ☁️ etc.)
- Colored terminal output using `colorama`
- Graceful error handling for:
  - Invalid / misspelled city names
  - No internet connection
  - Request timeouts
  - Invalid or missing API key
  - Other API errors
- Keeps asking if you'd like to check another city until you choose to exit

---

## 🔧 Requirements

- Python 3.8 or higher
- A free OpenWeatherMap API key

---

## 🔑 How to Get a Free API Key (OpenWeatherMap)

1. Go to [https://home.openweathermap.org/users/sign_up](https://home.openweathermap.org/users/sign_up)
2. Create a free account (email + password).
3. Once logged in, go to the **"API keys"** tab: [https://home.openweathermap.org/api_keys](https://home.openweathermap.org/api_keys)
4. Copy the default API key shown there (or generate a new one).
5. **Important:** New API keys can take anywhere from a few minutes up to 1–2 hours
   to activate. If you get an "Invalid API key" error right after signing up,
   just wait a bit and try again.

---

## 🛠️ Setup Instructions (Step by Step)

### 1. Create the project folder and files

Create a folder named `weather_app` and place the following files inside it
(all files are provided in this project):

- `weather.py`
- `.env`
- `requirements.txt`
- `README.md`
- `.gitignore`

You can create this folder anywhere on your computer, e.g. on your Desktop,
and then open that folder in **VS Code** (`File > Open Folder...`).

### 2. Add your API key to `.env`

Open the `.env` file and replace the placeholder with your real API key:

```
OPENWEATHER_API_KEY=your_actual_api_key_here
```

> ⚠️ Never commit your real `.env` file to a public GitHub repository —
> that's exactly why it's listed in `.gitignore`.

### 3. Create a virtual environment (recommended)

Open a terminal inside VS Code (`Terminal > New Terminal`) in the project folder,
then run:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

With the virtual environment activated, run:

```bash
pip install -r requirements.txt
```

This installs:
- `requests` — for making HTTP calls to the weather API
- `python-dotenv` — for loading your API key from the `.env` file
- `colorama` — for colored terminal text (cross-platform, including Windows)

### 5. Run the app

```bash
python weather.py
```

(On macOS/Linux you may need `python3 weather.py` instead.)

### 6. Use the app

- Enter any city name when prompted (e.g. `London`, `New York`, `Tokyo`).
- View the formatted, colorful weather report.
- When asked "Do you want to search another city? (y/n)", type:
  - `y` or `yes` to search again
  - `n` or `no` (or anything else) to exit

---

## 🧪 Example Run

```
🌍 Welcome to the CLI Weather App! 🌍

Enter a city name: London

=============================================
  Weather Report for London, GB ☁️
=============================================
  Condition     : Overcast Clouds ☁️
  Temperature   : 17.4 °C
  Feels Like    : 17.1 °C
  Humidity      : 68 %
  Pressure      : 1014 hPa
  Wind Speed    : 4.1 m/s
=============================================

Do you want to search another city? (y/n): n

👋 Thanks for using the Weather App. Goodbye!
```

---

## ❗ Troubleshooting

| Problem | Likely Cause | Fix |
|---|---|---|
| `❌ No API key found` | `.env` file missing or empty | Make sure `.env` exists and contains `OPENWEATHER_API_KEY=...` |
| `❌ Invalid API key` | Key is wrong or not yet activated | Double-check the key; wait up to a couple hours after sign-up |
| `❌ City not found` | Typo in city name | Check spelling, try `City,CountryCode` (e.g. `Paris,FR`) |
| `❌ No internet connection` | Network issue | Check your Wi-Fi/Ethernet connection |
| Colors not showing on Windows | Terminal issue | Make sure `colorama.init()` is called (already done in `weather.py`) |

---

## 📄 License

Free to use and modify for personal or educational purposes.
