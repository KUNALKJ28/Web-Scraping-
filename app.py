import requests
from bs4 import BeautifulSoup
import csv

def scrape_products(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    products = []
    # For demo, scrape quotes (adapt selectors for real e-commerce)
    for item in soup.find_all('div', class_='quote'):
        name = item.find('span', class_='text').text.strip()
        price = "N/A"  # Placeholder; real site would have price selector (e.g., item.find('span', class_='a-price-whole'))
        rating = item.find('div', class_='tags').text.strip()  # Placeholder for rating (e.g., item.find('span', class_='a-icon-alt'))
        products.append({'name': name, 'price': price, 'rating': rating})
    
    return products

def save_to_csv(products, filename='products.csv'):
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['name', 'price', 'rating'])
        writer.writeheader()
        writer.writerows(products)

def print_structured_data(products):
    print("\nScraped Product Data (Structured Format):")
    print("-" * 80)
    print(f"{'Name':<50} {'Price':<10} {'Rating':<20}")
    print("-" * 80)
    for product in products:
        print(f"{product['name']:<50} {product['price']:<10} {product['rating']:<20}")
    print("-" * 80)

def main():
    url = 'http://quotes.toscrape.com/'  # Demo site; replace with e.g., Amazon product page
    products = scrape_products(url)
    save_to_csv(products)
    print_structured_data(products)  # Print in structured format
    print("Data scraped, displayed above, and saved to products.csv")

if __name__ == "__main__":
    main()