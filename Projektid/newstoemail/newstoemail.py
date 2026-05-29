import requests

topic = "tesla"
api_key = "{API key is removed because of security reasons}"
url = f"https://newsapi.org/v2/everything?q={topic}&from=2025-08-08&sortBy=publishedAt&apiKey={api_key}"

# tee päring
request = requests.get(url)

# Saab sisu
content = request.json()

# Võtab artiklite pealkirjad ja lühikese sisu.
body = ""
# for article in content["articles"][:20]:
#     if article["title"] is not None:
#         body = body + article["title"] + "\n" \
#         + article["description"] + "\n" \
#         + article["url"] + 2* "\n"
#         print(body)
