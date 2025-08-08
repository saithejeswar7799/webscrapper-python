import requests
from bs4 import BeautifulSoup

# URL of the news website (example: BBC)
URL = "https://www.bbc.com/news"

# Send GET request to fetch the HTML content
response = requests.get(URL)

# Check if request was successful
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')

    # Find all <h2> tags or tags with class used for headlines
    # BBC often uses <h2> with specific classes for headlines
    headlines = []

    for h2 in soup.find_all('h2'):
        text = h2.get_text(strip=True)
        if text and text not in headlines:
            headlines.append(text)

    # Save to text file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for i, headline in enumerate(headlines, 1):
            file.write(f"{i}. {headline}\n")

    print(f"✅ {len(headlines)} headlines saved to 'headlines.txt'")
else:
    print("❌ Failed to retrieve the page. Status Code:", response.status_code)
