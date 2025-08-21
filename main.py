import requests
import smtplib, ssl
import os
from dotenv import find_dotenv, load_dotenv

# Storing credentials under environment variables
dotenv_path = find_dotenv()
load_dotenv(dotenv_path)
api_key = os.getenv("API_KEY")
url = "https://newsapi.org/v2/top-headlines?" \
        "sources=techcrunch&" \
       f"apiKey={api_key}&" \
       "language=en"

# Connect with email server
def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = os.getenv("EMAIL")
    password = os.getenv("PASSWORD")

    receiver = os.getenv("EMAIL")
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)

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

# Needed for email server to interpret text data properly
body = body.encode("utf-8")

send_email(message=body)