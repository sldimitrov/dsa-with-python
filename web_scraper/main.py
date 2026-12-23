import requests
from bs4 import BeautifulSoup
import csv

url = "https://quotes.toscrape.com/"
response = requests.get(url)
response.raise_for_status()

print(response.status_code)
soup = BeautifulSoup(response.text, 'html.parser')

quotes = []

for card in soup.select("div.quote"):
    quote_element = card.select_one("span.text")
    author_element = card.select_one("small.author")

    if quote_element is None or author_element is None:
        continue

    tags = [
        tag.get_text(strip=True)
        for tag in card.select("a.tag")
    ]

    quotes.append({
        "quote": quote_element.get_text(strip=True),
        "author": author_element.get_text(strip=True),
        "tags": ", ".join(tags)
    })

for item in quotes[:3]:
    print(item)

fieldnames = ["quote", "author", "tags"]

with open(
        'quotes.csv', "w", newline="", encoding="utf-8"
    ) as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(quotes)

print(f"Saved {len(quotes)} quotes to quotes.csv")