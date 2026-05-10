import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# GENERAL SETTINGS
st.set_page_config(
    page_title="University Dashboard",
    layout="wide"
)

st.title("🎓 University Student Dashboard")

# LOAD DATASET
df = pd.read_csv("university_student_data.csv")

# SIDEBAR
st.sidebar.header("Filters")

selected_year = st.sidebar.selectbox(
    "Select Year",
    sorted(df["Year"].unique())
)

selected_term = st.sidebar.selectbox(
    "Select Term",
    df["Term"].unique()
)

# FILTRAR DATOS
filtered_df = df[
    (df["Year"] == selected_year) &
    (df["Term"] == selected_term)
]

# KPIs
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Applications",
    int(filtered_df["Applications"].mean())
)

col2.metric(
    "Admitted",
    int(filtered_df["Admitted"].mean())
)

col3.metric(
    "Enrolled",
    int(filtered_df["Enrolled"].mean())
)

col4.metric(
    "Retention Rate",
    f"{filtered_df['Retention Rate (%)'].mean():.1f}%"
)

# GRAPHIC 1 - RETENTION

st.subheader(" Retention Trend")

retention = df.groupby("Year")["Retention Rate (%)"].mean()

fig1, ax1 = plt.subplots(figsize=(10,5))

ax1.plot(
    retention.index,
    retention.values,
    marker='o'
)

ax1.set_xlabel("Year")
ax1.set_ylabel("Retention Rate (%)")

st.pyplot(fig1)

# GRAPHIC 2 - SATISFACTION


st.subheader(" Student Satisfaction")

satisfaction = df.groupby("Year")["Student Satisfaction (%)"].mean()

fig2, ax2 = plt.subplots(figsize=(10,5))

sns.barplot(
    x=satisfaction.index,
    y=satisfaction.values,
    ax=ax2
)

ax2.set_xlabel("Year")
ax2.set_ylabel("Satisfaction (%)")

st.pyplot(fig2)


# GRAPHIC 3 - ENROLLMENT


st.subheader(" Enrollment by Department")

departments = {
    "Engineering": filtered_df["Engineering Enrolled"].sum(),
    "Business": filtered_df["Business Enrolled"].sum(),
    "Arts": filtered_df["Arts Enrolled"].sum(),
    "Science": filtered_df["Science Enrolled"].sum()
}

fig3, ax3 = plt.subplots(figsize=(7,7))

ax3.pie(
    departments.values(),
    labels=departments.keys(),
    autopct='%1.1f%%'
)

st.pyplot(fig3)

# TABLE
st.subheader(" Filtered Data")

st.dataframe(filtered_df)

# FOOTER
st.caption("Data Mining Dashboard using Streamlit")