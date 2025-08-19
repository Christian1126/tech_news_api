import requests
api_key = "8253285d1ef14b34930e0e06e28b53fd"
url = "https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=8253285d1ef14b34930e0e06e28b53fd"

# Create a request
request = requests.get(url)

# Transfer data to a dict
content = request.json()

# Access titles and descriptions
for article in content["articles"]:
    print(article["title"])
