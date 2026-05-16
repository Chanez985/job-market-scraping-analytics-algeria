import pandas as pd
import re
from pathlib import Path


SKILLS_KEYWORDS = {
    "SQL": ["sql", "join", "joins", "aggregation", "aggregations", "subquery", "subqueries"],
    "Python": ["python", "pandas", "numpy"],
    "Excel": ["excel", "google sheets", "spreadsheet"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Looker": ["looker"],
    "Google Data Studio": ["data studio", "looker studio", "google data studio"],
    "Web Scraping": ["web scraping", "scraping", "beautifulsoup", "selenium"],
    "API": ["api"],
    "Automation": ["automation", "automated", "automatisés", "automatisation"],
    "Dashboarding": ["dashboard", "dashboards", "visualisation", "data visualization"],
    "KPI Reporting": ["kpi", "reporting", "reports", "rapports"],
    "Data Cleaning": ["clean", "cleaning", "nettoyer", "structurer", "data cleaning"],
    "Anomaly Detection": ["anomaly", "anomalies", "détection", "alertes"],
    "Business Analysis": ["business", "decision", "prise de décision", "actionable"],
}


def clean_text(text):
    """
    Clean raw job description text.
    """
    if pd.isna(text):
        return ""

    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    text = text.strip()

    return text


def extract_skills(description):
    """
    Extract required skills from a job description using keyword matching.
    """
    found_skills = []

    for skill, keywords in SKILLS_KEYWORDS.items():
        for keyword in keywords:
            if keyword.lower() in description:
                found_skills.append(skill)
                break

    return ", ".join(sorted(set(found_skills)))


def main():
    input_path = Path("data/raw/raw_job_postings.csv")
    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "clean_job_postings.csv"

    df = pd.read_csv(input_path)

    df["clean_description"] = df["description"].apply(clean_text)
    df["required_skills"] = df["clean_description"].apply(extract_skills)
    df["description_length"] = df["clean_description"].apply(len)

    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("Cleaning completed successfully.")
    print(f"Saved file: {output_path}")
    print(df[["company", "job_title", "location", "required_skills"]])


if __name__ == "__main__":
    main()