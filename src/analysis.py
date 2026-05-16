import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def load_data(path):
    """
    Load cleaned job postings dataset.
    """
    return pd.read_csv(path)


def create_skills_frequency(df):
    """
    Transform required_skills column into a skills frequency table.
    """
    skills_series = (
        df["required_skills"]
        .dropna()
        .str.split(", ")
        .explode()
        .str.strip()
    )

    skills_frequency = (
        skills_series
        .value_counts()
        .reset_index()
    )

    skills_frequency.columns = ["skill", "frequency"]

    return skills_frequency


def plot_top_skills(skills_frequency, output_path):
    """
    Create and save a bar chart of the most requested skills.
    """
    top_skills = skills_frequency.head(15)

    plt.figure(figsize=(10, 6))
    plt.bar(top_skills["skill"], top_skills["frequency"])
    plt.title("Most Requested Skills in Data Analyst Job Postings")
    plt.xlabel("Skill")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig(output_path, dpi=300)
    plt.close()


def create_summary_report(df, skills_frequency, output_path):
    """
    Create a simple text summary report.
    """
    total_jobs = len(df)
    companies = df["company"].nunique()
    locations = df["location"].nunique()

    top_skills = skills_frequency.head(10)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Job Market Scraping & Analytics – Algeria\n")
        file.write("=" * 50 + "\n\n")

        file.write("Project Summary\n")
        file.write("-" * 20 + "\n")
        file.write(f"Total job postings analyzed: {total_jobs}\n")
        file.write(f"Number of companies: {companies}\n")
        file.write(f"Number of locations: {locations}\n\n")

        file.write("Top Requested Skills\n")
        file.write("-" * 20 + "\n")

        for _, row in top_skills.iterrows():
            file.write(f"{row['skill']}: {row['frequency']}\n")

        file.write("\nBusiness Insight\n")
        file.write("-" * 20 + "\n")
        file.write(
            "The analysis highlights the importance of SQL, Python, Excel, dashboarding, "
            "automation and KPI reporting for Data Analyst roles in Algeria. "
            "These skills are especially relevant for operational and marketplace-oriented companies.\n"
        )


def main():
    input_path = Path("data/processed/clean_job_postings.csv")

    reports_dir = Path("outputs/reports")
    figures_dir = Path("outputs/figures")

    reports_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    skills_frequency_path = reports_dir / "skills_frequency.csv"
    chart_path = figures_dir / "top_requested_skills.png"
    summary_path = reports_dir / "summary_report.txt"

    df = load_data(input_path)

    skills_frequency = create_skills_frequency(df)

    skills_frequency.to_csv(skills_frequency_path, index=False, encoding="utf-8-sig")

    plot_top_skills(skills_frequency, chart_path)

    create_summary_report(df, skills_frequency, summary_path)

    print("Analysis completed successfully.")
    print(f"Saved skills frequency table: {skills_frequency_path}")
    print(f"Saved chart: {chart_path}")
    print(f"Saved summary report: {summary_path}")
    print()
    print(skills_frequency)


if __name__ == "__main__":
    main()