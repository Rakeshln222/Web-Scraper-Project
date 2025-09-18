import requests
from bs4 import BeautifulSoup
import csv

# Website to scrape
URL = 'https://www.bbc.com/news'

# Send request to the website
response = requests.get(URL)

# Parse the HTML content
soup = BeautifulSoup(response.content, 'html.parser')

# Find all headlines (h3 tags)
headlines = soup.find_all('h3')

# Open a CSV file to save the headlines
with open('headlines.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Headline'])  # Column header

    # Loop through the first 10 headlines
    for headline in headlines[:10]:
        text = headline.get_text(strip=True)
        if text:
            writer.writerow([text])  # Save each headline
            print(text)  # Also print it on the screen

print("\nHeadlines have been saved to 'headlines.csv'")
