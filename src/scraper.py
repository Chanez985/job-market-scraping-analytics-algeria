import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
from pathlib import Path


def scrape_yassir_job(url):
    """
    Scrape a Yassir job posting page and extract basic job information.
    """

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    page_text = soup.get_text(separator=" ", strip=True)

    job_data = {
        "source": "Yassir Careers",
        "job_url": url,
        "job_title": "Data Analyst",
        "company": "Yassir",
        "location": "Algiers, Algeria",
        "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "description": page_text
    }

    return job_data


def main():
    yassir_url = "https://yassir.com/en/career/data_analyst_eea322f7-19be-45dd-ac9a-d3d79934566a"

    job = scrape_yassir_job(yassir_url)

    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "raw_job_postings.csv"

    df = pd.DataFrame([job])
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("Scraping completed successfully.")
    print(f"Saved file: {output_path}")
    print(df[["company", "job_title", "location", "source"]])


if __name__ == "__main__":
    main()