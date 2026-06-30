import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

# Create a list to store all data
data = []

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    rating = book.p["class"][1]  # Gets the word rating (One, Two, Three...)
    
    data.append({
        "Title": title,
        "Price": price,
        "Rating": rating
    })


# Save to CSV
df = pd.DataFrame(data)
df.to_csv("books_dataset.csv", index=False)
print(f"Saved {len(data)} books to books_dataset.csv!")
