import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


st.set_page_config(
    page_title="Job Market Analytics Algeria",
    page_icon="📊",
    layout="wide"
)


@st.cache_data
def load_jobs_data():
    path = Path("data/processed/clean_job_postings.csv")
    return pd.read_csv(path)


@st.cache_data
def load_skills_data():
    path = Path("outputs/reports/skills_frequency.csv")
    return pd.read_csv(path)


jobs_df = load_jobs_data()
skills_df = load_skills_data()


st.title("📊 Job Market Scraping & Analytics – Algeria")
st.markdown(
    """
    This dashboard analyzes Data Analyst job postings in Algeria, 
    with a focus on operational analytics, marketplace analytics, 
    KPI reporting and technical skills required by employers.
    """
)


st.divider()


col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Job postings analyzed", len(jobs_df))

with col2:
    st.metric("Companies", jobs_df["company"].nunique())

with col3:
    st.metric("Locations", jobs_df["location"].nunique())


st.divider()


st.subheader("Most Requested Skills")

fig = px.bar(
    skills_df.sort_values("frequency", ascending=False),
    x="skill",
    y="frequency",
    title="Skills Frequency in Data Analyst Job Postings",
    text="frequency"
)

fig.update_layout(
    xaxis_title="Skill",
    yaxis_title="Frequency",
    xaxis_tickangle=-45
)

st.plotly_chart(fig, use_container_width=True)


st.divider()


st.subheader("Job Postings Dataset")

display_columns = [
    "company",
    "job_title",
    "location",
    "source",
    "required_skills",
    "job_url"
]

st.dataframe(jobs_df[display_columns], use_container_width=True)


st.divider()


st.subheader("Business Insights")

st.markdown(
    """
    Based on the analyzed job posting, the Data Analyst role requires a combination of:

    - Strong data processing skills using SQL and Python
    - Advanced spreadsheet skills with Excel or Google Sheets
    - Dashboarding and data visualization tools such as Power BI, Tableau, Looker or Google Data Studio
    - Automation and reporting capabilities
    - Operational and business-oriented analysis
    - Ability to translate business needs into actionable KPIs

    This confirms the importance of building a profile that combines technical skills, 
    business understanding and clear communication of insights.
    """
)