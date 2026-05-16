# Job Market Scraping & Analytics – Algeria

## Project Overview

This project analyzes Data Analyst job offers in Algeria, with a focus on Algiers.

The objective is to collect, clean and analyze job posting data in order to identify:
- Most requested technical skills
- Most common job titles
- Companies recruiting data profiles
- Tools required by employers such as SQL, Python, Power BI and Excel
- Trends in junior data analyst job requirements

## Business Value

This project helps understand the Algerian data job market and provides actionable insights for candidates, recruiters and training institutions.

## Main Steps

1. Web scraping of public job postings
2. Data cleaning and structuring
3. Skills extraction from job descriptions
4. Exploratory data analysis
5. Interactive dashboard creation

## Tools Used

- Python
- Pandas
- BeautifulSoup
- Requests
- Plotly
- Streamlit
- Excel / CSV

## Target Job Roles

- Data Analyst
- Business Analyst
- BI Analyst
- Reporting Analyst
- Junior Data Scientist# Job Market Scraping & Analytics – Algeria

## Overview

This project is a Data Analyst portfolio project focused on analyzing job market requirements for Data Analyst roles in Algeria.

The project collects, cleans and analyzes job posting data in order to identify the most requested technical and business skills, especially for operational analytics, marketplace analytics, dashboarding and KPI reporting roles.

The first case study is based on a Data Analyst job posting from Yassir, one of the leading super apps in the Maghreb region.

## Project Objective

The objective of this project is to answer the following business question:

> What skills are required for Data Analyst roles in Algeria, especially in operational and marketplace-oriented companies?

## Business Context

Companies such as ride-hailing, delivery, fintech, telecom and e-commerce platforms rely heavily on data to monitor operational performance, improve decision-making and optimize business processes.

This project helps identify key skills expected from Data Analysts, including:

- SQL
- Python
- Excel / Google Sheets
- Power BI / Tableau / Looker
- Dashboarding
- KPI reporting
- Automation
- Web scraping
- Data cleaning
- Operational analysis

## Features

- Web scraping of public job posting data
- Data cleaning and text preprocessing
- Skills extraction using keyword matching
- Exploratory data analysis
- Skills frequency analysis
- Automated summary report
- Interactive Streamlit dashboard

## Tools & Technologies

- Python
- Pandas
- Requests
- BeautifulSoup
- Matplotlib
- Plotly
- Streamlit
- CSV
- Git / GitHub

## Project Structure

```text
job-market-scraping-analytics-algeria/
│
├── data/
│   ├── raw/
│   │   └── raw_job_postings.csv
│   └── processed/
│       └── clean_job_postings.csv
│
├── dashboard/
│   └── app.py
│
├── outputs/
│   ├── figures/
│   │   └── top_requested_skills.png
│   └── reports/
│       ├── skills_frequency.csv
│       └── summary_report.txt
│
├── src/
│   ├── scraper.py
│   ├── cleaning.py
│   └── analysis.py
│
├── requirements.txt
├── README.md
└── .gitignore
Dashboard Preview

The dashboard displays:

Number of job postings analyzed
Number of companies
Number of locations
Most requested skills
Clean job postings dataset
Business insights
Key Insights

Based on the analyzed job posting, the Data Analyst role requires a combination of:

Strong SQL skills for joins, aggregations and subqueries
Python skills for data processing using pandas and numpy
Advanced Excel or Google Sheets skills
Dashboarding and data visualization tools
KPI reporting and business-oriented analysis
Automation and reporting capabilities
Ability to transform business needs into actionable indicators
How to Run the Project
1. Clone the repository
git clone https://github.com/your-username/job-market-scraping-analytics-algeria.git
cd job-market-scraping-analytics-algeria
2. Create a virtual environment
python -m venv venv
3. Activate the environment

On Windows:

venv\Scripts\activate
4. Install dependencies
pip install -r requirements.txt
5. Run the scraper
python src/scraper.py
6. Clean the data
python src/cleaning.py
7. Run the analysis
python src/analysis.py
8. Launch the dashboard
streamlit run dashboard/app.py
Portfolio Value

This project demonstrates practical Data Analyst skills required in real business environments:

Collecting data from public web pages
Cleaning and structuring raw text data
Extracting business-relevant information
Creating analytical reports
Building dashboards
Communicating insights clearly
Author

Chinez Benidir
Data Analyst | Business Analyst
ENSSEA – Data Science & Statistics
GitHub:Chanez985```text