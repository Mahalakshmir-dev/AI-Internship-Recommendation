
import pandas as pd
from recommendation import recommend_internships
from collaborative import collaborative_recommendations


def hybrid_recommendations(student_skills, domain, student_id):

    # Content-based recommendations
    content = recommend_internships(student_skills, domain)

    content = content[["internship_id", "match_percentage"]].copy()

    # Collaborative recommendations
    collaborative = collaborative_recommendations(student_id)

    if collaborative.empty:
        content["collaborative_score"] = 0
    else:
        content = content.merge(
            collaborative,
            on="internship_id",
            how="left"
        )

        content["collaborative_score"] = (
            content["collaborative_score"].fillna(0)
        )

    # Normalize collaborative score
    maximum = content["collaborative_score"].max()

    if maximum > 0:
        content["collaborative_score"] = (
            content["collaborative_score"] / maximum * 100
        )

    # Hybrid score: 60% content + 40% collaborative
    content["hybrid_score"] = (
        0.6 * content["match_percentage"] +
        0.4 * content["collaborative_score"]
    )

    # Add internship details
    data = pd.read_csv("dataset.csv")

    results = content.merge(
        data,
        on="internship_id",
        how="left"
    )

    return results.sort_values(
        by="hybrid_score",
        ascending=False
    )
