import requests
from django.shortcuts import render
from django.contrib import messages
import datetime

def home(request):
    if request.method == 'POST' and 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'indore'

    # Weather API
    weather_url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=1db543ebccbb17690d67c1acd4cb56f4'
    PARAMS = {'units': 'metric'}

    # Google Custom Search API (for background image)
    API_KEY = 'AIzaSyDbKN5fwCLz5BfNeG6BhL3xnZJZdZ7nvvw'
    SEARCH_ENGINE_ID = '67185fc6ae297437f'
    query = city + " 1920x1080"
    search_url = f"https://www.googleapis.com/customsearch/v1?key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}&start=1&searchType=image&imgSize=xlarge"

    # Default fallback image
    fallback_image = 'https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600'

    try:
        # Weather Data
        weather_data = requests.get(weather_url, params=PARAMS).json()
        description = weather_data['weather'][0]['description']
        icon = weather_data['weather'][0]['icon']
        temp = weather_data['main']['temp']
        day = datetime.date.today()

        # Image from Google Custom Search
        city_image_data = requests.get(search_url).json()
        search_items = city_image_data.get("items")

        if search_items and len(search_items) > 1:
            image_url = search_items[1]['link']
        else:
            image_url = fallback_image

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occurred': False,
            'image_url': image_url
        })

    except Exception as e:
        # Log error if needed: print(str(e))
        messages.error(request, 'City information is not available to Weather API')
        day = datetime.date.today()
        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': 'indore',
            'exception_occurred': True,
            'image_url': fallback_image
        })