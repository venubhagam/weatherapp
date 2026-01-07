from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

def home(request):
    if "city" in request.POST:
        city = request.POST['city']
    else:
        city = 'indore'

    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=cf762e993fdc1ebc4958db1429e290cb'
    PARAMS = {'units': 'metric'}

    API_KEY = 'AIzaSyA8LaGPWoe3Y8ny1kBF2dPtXpSdzmbzY1M'
    SEARCH_ENGINE_ID = '15740ea5ee0f0455c'

    query = city + " 1920x1080"
    page = 1
    start = (page - 1) * 10 + 1
    searchType = 'image'
    city_url = f"https://www.googleapis.com/customsearch/v1?key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}&start={start}&searchType={searchType}&imgSize=xlarge"

    try:
        data = requests.get(city_url).json()
        search_items = data.get("items")

        if search_items and len(search_items) > 1:
            image_url = search_items[1].get('link', '')
        elif search_items and len(search_items) > 0:
            image_url = search_items[0].get('link', '')
        else:
            image_url = "https://via.placeholder.com/800x400.png?text=No+Image+Found"

        weather_data = requests.get(url,params= PARAMS).json()
        description = weather_data['weather'][0]['description']
        icon = weather_data['weather'][0]['icon']
        temp = weather_data['main']['temp']
        day = datetime.date.today()

        return render(request, 'index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occurred': False,
            'image_url': image_url
        })

    except Exception as e:
        messages.error(request, f"Error fetching data: {e}")
        day = datetime.date.today()
        return render(request, 'index.html', {
            'description': 'clear sky',
            'icon': 'old',
            'temp': 25,
            'day': day,
            'city': 'indore',
            'exception_occurred': True,
            'image_url': "https://via.placeholder.com/800x400.png?text=Error"
        })


