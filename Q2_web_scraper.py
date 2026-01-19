
import requests
from bs4 import BeautifulSoup
import csv



def scrape_titles(url: str):
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    titles = []
    for tag in soup.select("h1, h2, h3"):
        text = tag.get_text(strip=True)
        if text:
            titles.append(text)

    return titles



def scrape_links(url: str):
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    links = soup.select("a")

    data = []
    for link in links:
        text = link.get_text(strip=True)
        href = link.get("href")

        if href:
            data.append({"text": text, "href": href})

    return data


def save_links_to_csv(links_data, output_csv: str):
    if not links_data:
        print("⚠️ No links found to save.")
        return

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "href"])
        writer.writeheader()
        writer.writerows(links_data)

    print("✅ Links saved to:", output_csv)



if __name__ == "__main__":
    print("=== Q2 Simple Web Scraper ===")

    url = "https://example.com"  

    titles = scrape_titles(url)
    print("\n✅ Extracted Titles:")
    for t in titles:
        print("-", t)

    links = scrape_links(url)
    print(f"\n✅ Total Links Found: {len(links)}")

    save_links_to_csv(links, "scraped_links.csv")
