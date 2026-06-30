import streamlit as st
import pandas as pd
import plotly.express as px


df = pd.read_csv("dubai_jobs.csv")

# clean column names
df.columns = df.columns.str.strip()


st.title("Dubai Job Market Analytics Dashboard")


# KPI

col1,col2,col3 = st.columns(3)


col1.metric(
    "Total Jobs",
    len(df)
)


col2.metric(
    "Average Salary",
    round(df["Salary_AED"].mean())
)


col3.metric(
    "Top Sector",
    df["Sector"].mode()[0]
)



# Salary Chart

salary = df.groupby(
    "Sector"
)["Salary_AED"].mean().reset_index()


fig = px.bar(
    salary,
    x="Sector",
    y="Salary_AED",
    title="Highest Paying Sectors"
)

st.plotly_chart(fig)



# Skills Analysis

skills = df["Skills"].dropna().str.split(",").explode()

skill_count = skills.value_counts().reset_index()

skill_count.columns = [
    "Skill",
    "Count"
]


fig2 = px.bar(
    skill_count,
    x="Skill",
    y="Count",
    title="Most Demanded Skills"
)

st.plotly_chart(fig2)



# Data Table

st.subheader("Job Data")

st.dataframe(df)