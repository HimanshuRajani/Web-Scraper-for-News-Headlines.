import requests
from bs4 import BeautifulSoup

# website from which we will fetch headlines
URL = "https://www.bbc.com/news"

def scrape_headlines(url):
    """Fetch and parse news headlines from the given URL."""
    response = requests.get(url)
    if response.status_code != 200: # 200 specify the sucessful loading of the page we have suggested. whereas '404','403', are some of the error status codes
        print("Failed to retrieve page")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []
    for h in soup.find_all("h2"):  # Headlines are usually in <h2> tags
        text = h.get_text(strip=True)
        if text and text not in headlines:
            headlines.append(text)

    return headlines

def save_to_file(headlines, filename="headlines.txt"):
    """Save headlines to a file, skipping duplicates if they already exist."""
    try:
        # Read existing headlines from file if available
        with open(filename, "r", encoding="utf-8") as f:
            existing = set(line.strip() for line in f.readlines())
    except FileNotFoundError:
        existing = set()

    # Append only new headlines
    with open(filename, "a", encoding="utf-8") as f:
        new_count = 0
        for line in headlines:
            if line not in existing:
                f.write(line + "\n")
                new_count += 1

    print(f"✅ Added {new_count} new headlines to {filename} (skipped {len(headlines) - new_count} duplicates)")

if __name__ == "__main__":
    headlines = scrape_headlines(URL)
    if headlines:
        save_to_file(headlines)
        print("\nSample headlines:")
        for h in headlines[:10]:
            print("•", h)
    else:
        print("No headlines found.")
