
import pandas as pd


def preprocess_data(file_path="dataset.csv"):

    data = pd.read_csv(file_path)

    # Remove duplicate records
    data = data.drop_duplicates(subset="internship_id")

    # Handle missing values
    text_columns = [
        "company", "role", "skills",
        "qualification", "location",
        "duration", "stipend", "domain"
    ]

    for column in text_columns:
        data[column] = data[column].fillna("Not Specified")

    # Clean text columns
    for column in text_columns:
        data[column] = data[column].astype(str).str.strip()

    # Clean skills
    data["skills"] = data["skills"].str.replace(
        r"\s*,\s*", ", ", regex=True
    )

    return data


if __name__ == "__main__":

    cleaned_data = preprocess_data()

    cleaned_data.to_csv(
        "cleaned_dataset.csv",
        index=False
    )

    print("Data preprocessing completed!")
    print("Total records:", len(cleaned_data))
    print(cleaned_data.head())
