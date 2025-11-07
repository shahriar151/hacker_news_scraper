import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

titles, links, scores = [], [], []

for page in range(1, 5):  # pages 1–4 → around 120 stories total
    url = f"https://news.ycombinator.com/news?p={page}"
    print(f"Scraping page {page} ...")
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    stories = soup.find_all("tr", class_="athing")

    for story in stories:
        title_tag = story.find("span", class_="titleline")
        if title_tag and title_tag.a:
            title = title_tag.a.text.strip()
            link = title_tag.a["href"]
        else:
            title = None
            link = None

        next_row = story.find_next_sibling("tr")
        score_tag = next_row.find("span", class_="score")
        score = score_tag.text if score_tag else "0 points"

        titles.append(title)
        links.append(link)
        scores.append(score)

    time.sleep(1)  # polite delay between pages

data = pd.DataFrame({
    "Title": titles,
    "Link": links,
    "Score": scores
})

# Clean numeric score
data["Score"] = data["Score"].str.extract("(\d+)").fillna(0).astype(int)

data.to_excel("hacker_news_multi_page.xlsx", index=False)
print(f"✅ Scraped {len(data)} rows and saved to hacker_news_multi_page.xlsx successfully!")
