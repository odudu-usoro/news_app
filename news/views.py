from django.shortcuts import render

import requests
from django.conf import settings

# Create your views here.
def news_view(request):
    #GETTING KEYWORD REQUEST FROM THE NEWS API
    print("Request method:", request.method)
    if request.method == 'POST':
        keyword_name = request.POST.get('keyword')

        apiKey = settings.NEWS_API_KEY
        url = f"https://newsapi.org/v2/everything?q={keyword_name}&from=2025-09-27&sortBy=popularity&apiKey={apiKey}"
