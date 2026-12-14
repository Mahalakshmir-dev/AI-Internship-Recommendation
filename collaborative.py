
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


def collaborative_recommendations(student_id):

    interactions = pd.read_csv("interactions.csv")

    # Student-Internship rating matrix
    rating_matrix = interactions.pivot_table(
        index="student_id",
        columns="internship_id",
        values="rating",
        fill_value=0
    )

    # Check student exists
    if student_id not in rating_matrix.index:
        return pd.DataFrame()

    # Calculate student similarity
    similarity = cosine_similarity(rating_matrix)

    similarity_df = pd.DataFrame(
        similarity,
        index=rating_matrix.index,
        columns=rating_matrix.index
    )

    # Find similar students
    similar_students = similarity_df[student_id].drop(
        student_id
    ).sort_values(ascending=False)

    # Calculate recommendations
    scores = pd.Series(0.0, index=rating_matrix.columns)

    for other_student, similarity_score in similar_students.items():

        scores += (
            rating_matrix.loc[other_student] * similarity_score
        )

    # Remove already rated internships
    rated = rating_matrix.loc[student_id]
    scores = scores[rated == 0]

    return scores.sort_values(ascending=False).reset_index(
        name="collaborative_score"
    )
