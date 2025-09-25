import requests
from bs4 import BeautifulSoup

def scrape_headlines(url, output_file="headlines.txt"):
    """Scrapes top headlines from a news website and saves them to a text file."""
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    # You may change 'h2' based on the site's structure
    headlines = [tag.get_text(strip=True) for tag in soup.find_all("h2") if tag.get_text(strip=True)]

    if not headlines:
        print("No headlines found. Try adjusting the tag or class selector.")
        return

    with open(output_file, "w", encoding="utf-8") as f:
        for i, headline in enumerate(headlines, 1):
            f.write(f"{i}. {headline}\n")

    print(f"✅ {len(headlines)} headlines scraped and saved to {output_file}")

if __name__ == "__main__":
    # Example: BBC News. Replace with any public news site.
    url = "https://www.bbc.com/news"
    scrape_headlines(url)
