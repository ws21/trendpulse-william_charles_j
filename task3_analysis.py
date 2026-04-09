import pandas as pd
import numpy as np

filepath = "data/trends_clean.csv"

def main():
    try:
        df = pd.read_csv(filepath)
        print(f"Loaded data: {df.shape}")
    except Exception as e:
        print("Error loading CSV:", e)
        return

    print("\nFirst 5 rows:")
    print(df.head())

    avg_score = df["score"].mean()
    avg_comments = df["num_comments"].mean()

    print(f"\nAverage score   : {int(avg_score)}")
    print(f"Average comments: {int(avg_comments)}")
    print("\nNumPy Stats")

    scores = df["score"].values  

    print(f"Mean score   : {int(np.mean(scores))}")
    print(f"Median score : {int(np.median(scores))}")
    print(f"Std deviation: {int(np.std(scores))}")
    print(f"Max score    : {np.max(scores)}")
    print(f"Min score    : {np.min(scores)}")

    category_counts = df["category"].value_counts()
    top_category = category_counts.idxmax()
    print(f"\nMost stories in: {top_category} ({category_counts.max()} stories)")

    max_comments_row = df.loc[df["num_comments"].idxmax()]
    print(f"\nMost commented story: \"{max_comments_row['title']}\" — {max_comments_row['num_comments']} comments")

    df["engagement"] = df["num_comments"] / (df["score"] + 1)

    df["is_popular"] = df["score"] > avg_score

    output_file = "data/trends_analysed.csv"
    df.to_csv(output_file, index=False)

    print(f"\nSaved to {output_file}")

if __name__ == "__main__":
    main()