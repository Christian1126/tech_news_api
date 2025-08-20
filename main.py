import requests
from send_email import send_email

api_key = "8253285d1ef14b34930e0e06e28b53fd"
url = ("https://newsapi.org/v2/top-headlines?"
       "sources=techcrunch&"
       "apiKey=8253285d1ef14b34930e0e06e28b53fd&"
       "language=en")

# Create a request
request = requests.get(url)

# Transfer data to a dict
content = request.json()

# Access titles and descriptions and sending email
body = "Subject: Today's Latest Tech News" + "\n"
for article in content["articles"][:20]:
    body = (body + article["title"]
            + "\n" + article["description"]
            + "\n" + article["url"]
            + 2 * "\n")

body = body.encode("utf-8")
send_email(message=body)