import requests
from bs4 import BeautifulSoup

#Fetch the web page
url = "http://books.toscrape.com"
response = requests.get(url)

# Parse the HTML
soup = BeautifulSoup(response.text, "html.parser")

#Find all book containers
books = soup.find_all("article", class_="product_pod")

# Loop through each book and extract data
for book in books:
    title = book.h3.a["title"]           # Get the title
    price = book.find("p", class_="price_color").text  # Get the price
    print(f"Title: {title} | Price: {price}")