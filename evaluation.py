
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import mean_absolute_error, mean_squared_error


def evaluate_model():

    data = pd.read_csv("interactions.csv")

    # Create student-internship rating matrix
    matrix = data.pivot_table(
        index="student_id",
        columns="internship_id",
        values="rating",
        fill_value=0
    )

    actual = []
    predicted = []

    similarity = cosine_similarity(matrix)

    for i, student in enumerate(matrix.index):

        for internship in matrix.columns:

            rating = matrix.loc[student, internship]

            if rating > 0:

                other_ratings = matrix[internship].values.copy()
                other_ratings[i] = 0

                similarities = similarity[i].copy()
                similarities[i] = 0

                denominator = np.abs(similarities).sum()

                if denominator > 0:
                    prediction = np.dot(
                        similarities, other_ratings
                    ) / denominator

                    actual.append(rating)
                    predicted.append(prediction)

    if not actual:
        print("Not enough data to evaluate.")
        return

    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))

    print("Model Evaluation Results")
    print("------------------------")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))


if __name__ == "__main__":
    evaluate_model()
