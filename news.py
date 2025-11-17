import requests
from bs4 import BeautifulSoup

# Step 1: Request the web page
url = "https://news.ycombinator.com/"  # Example: Hacker News, change as needed
response = requests.get(url)
response.raise_for_status()  # Check that the request was successful

# Step 2: Parse the HTML with BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')

# Step 3: Find the headline elements (example: 'a' with class 'storylink')
headlines = []
for item in soup.find_all('a', class_='storylink'):
    headlines.append(item.get_text())

# Alternatively, if the site uses <h2> for headlines:
# for h2 in soup.find_all('h2'):
#     headlines.append(h2.get_text())

# Step 4: Save results to a TXT file
with open('headlines.txt', 'w', encoding='utf-8') as f:
    for line in headlines:
        f.write(line.strip() + '\n')

print(f"Extracted {len(headlines)} headlines. Saved to headlines.txt.")