
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_internships(student_skills, domain=""):

    data = pd.read_csv("dataset.csv")

    internship_text = (
        data["role"].fillna("") + " " +
        data["skills"].fillna("") + " " +
        data["domain"].fillna("")
    )

    student_profile = student_skills + " " + domain

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        list(internship_text) + [student_profile]
    )

    similarity = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )[0]

    data["match_percentage"] = similarity * 100

    recommendations = data.sort_values(
        by="match_percentage",
        ascending=False
    )

    return recommendations
