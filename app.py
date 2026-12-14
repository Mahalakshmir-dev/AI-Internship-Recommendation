
import streamlit as st
import pandas as pd
from recommendation import recommend_internships

st.set_page_config(
    page_title="AI Internship Finder",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Internship Recommendation System")
st.write("Discover internships that match your skills.")

data = pd.read_csv("dataset.csv")

# Dashboard
st.subheader("📊 Internship Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Total Internships", len(data))
col2.metric("Companies", data["company"].nunique())
col3.metric("Domains", data["domain"].nunique())

st.divider()

# Student profile
st.subheader("👩‍🎓 Student Profile")

name = st.text_input("Enter Your Name")

skills = st.text_area(
    "Enter Your Skills",
    placeholder="Python, SQL, Excel, Pandas"
)

domain = st.selectbox(
    "Choose Your Interested Domain",
    [
        "Data Science",
        "Data Analytics",
        "Artificial Intelligence",
        "Web Development",
        "Software Development"
    ]
)

# Internship filters
st.divider()
st.subheader("🔎 Internship Search Filters")

col1, col2 = st.columns(2)

with col1:
    company = st.selectbox(
        "Filter by Company",
        ["All"] + sorted(data["company"].dropna().unique().tolist())
    )

    location = st.selectbox(
        "Filter by Location",
        ["All"] + sorted(data["location"].dropna().unique().tolist())
    )

with col2:
    filter_domain = st.selectbox(
        "Filter by Internship Domain",
        ["All"] + sorted(data["domain"].dropna().unique().tolist())
    )

    stipend = st.selectbox(
        "Filter by Stipend",
        ["All", "Paid", "Unpaid"]
    )

# Recommendation button
if st.button("🔍 Find Internships", type="primary"):

    if not name.strip() or not skills.strip():

        st.warning("Please enter your name and skills.")

    else:

        results = recommend_internships(skills, domain)

        # Apply filters
        if company != "All":
            results = results[results["company"] == company]

        if location != "All":
            results = results[results["location"] == location]

        if filter_domain != "All":
            results = results[results["domain"] == filter_domain]

        if stipend == "Unpaid":
            results = results[
                results["stipend"].astype(str).str.lower() == "unpaid"
            ]

        elif stipend == "Paid":
            results = results[
                results["stipend"].astype(str).str.lower() != "unpaid"
            ]

        st.success(f"Welcome {name}! Your results are ready.")

        if results.empty:

            st.warning("No internships found. Try changing your filters.")

        else:

            results = results.head(5)

            st.subheader("🏆 Top Recommended Internships")

            for _, row in results.iterrows():

                with st.container(border=True):

                    st.subheader(row["role"])

                    st.write("**Company:**", row["company"])
                    st.write("**Skills:**", row["skills"])
                    st.write("**Location:**", row["location"])
                    st.write("**Duration:**", row["duration"])
                    st.write("**Stipend:**", row["stipend"])

                    score = float(row["match_percentage"])

                    st.progress(min(score / 100, 1.0))
                    st.write(f"**Match Score: {score:.2f}%**")

            # Match score chart
            st.divider()
            st.subheader("📈 Internship Match Analysis")

            chart_data = results[
                ["role", "match_percentage"]
            ].set_index("role")

            st.bar_chart(chart_data)

            # CSV Download
            csv_data = results.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Recommendations CSV",
                data=csv_data,
                file_name="internship_recommendations.csv",
                mime="text/csv"
            )
