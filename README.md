Flask Weather App

A simple Flask-based weather application that allows users to enter a city name and get the current weather details (temperature, description, and icon).

This project is built with Flask and uses the OpenWeatherMap API.

Features:
Enter a city name and fetch live weather details

Displays:
🌡 Temperature (°C)
🌥 Weather description
🌎 City name
🌄 Weather icon

Setup Instructions
1. Clone the repository
2. Create a virtual environment (optional but recommended)
3. Install dependencies from requirements.txt file
4. Get an OpenWeatherMap API Key
        This app requires your own API key from OpenWeatherMap:
        Go to -> OpenWeatherMap Sign Up
        Create a free account and log in
        Go to -> API Keys --Copy your key (looks like abc123def456...)
5. Hardcode the API key in app.py(line number 6)
6. Run the app