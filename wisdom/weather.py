import json
from urllib.parse import urlencode
from urllib.request import urlopen
from http.client import HTTPException

from django.shortcuts import render
from django.views.decorators.http import require_GET


# Nazwa miasta oraz jego szerokość i długość geograficzna.
CITIES = {
    "Łódź": (51.7592, 19.4560),
    "Gdańsk": (54.3520, 18.6466),
    "Katowice": (50.2649, 19.0238),
    "Kraków": (50.0647, 19.9450),
    "Lublin": (51.2465, 22.5684),
    "Poznań": (52.4064, 16.9252),
    "Szczecin": (53.4285, 14.5528),
    "Warszawa": (52.2297, 21.0122),
    "Wrocław": (51.1079, 17.0385),
    "Zakopane": (49.2992, 19.9496),
}


@require_GET
def weather(request):
    # 1. Odczytujemy nazwę miasta z adresu strony, np. /pogoda/?miasto=Kraków
    city = request.GET.get("miasto", "Łódź")
    context = {"cities": CITIES, "city": city}
    if city not in CITIES:
        context["error"] = "Wybierz miasto z listy."
        return render(request, "wisdom/weather.html", context, status=400)

    # 2. Przygotowujemy adres zapytania do Open-Meteo.
    latitude, longitude = CITIES[city]
    params = urlencode({
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,precipitation",
        "timezone": "Europe/Warsaw",
        "wind_speed_unit": "kmh",
    })
    url = "https://api.open-meteo.com/v1/forecast?" + params
   
  

    # 3. Pobieramy JSON i wybieramy z niego aktualne warunki.
    try:
        with urlopen(url, timeout=6) as response:
            data = json.load(response)
        current = data["current"]
        context["time"] = current["time"].replace("T", " ")
        context["weather"] = current
    except (OSError, HTTPException, ValueError, KeyError, TypeError, AttributeError):
        context["error"] = "Nie udało się pobrać pogody. Spróbuj ponownie za chwilę."

    # 4. Przekazujemy wynik do szablonu HTML.
    return render(request, "wisdom/weather.html", context)
