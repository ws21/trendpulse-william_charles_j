import pandas as pd
import os

filepath = "data/trends_20260410.json" 

def main():
    try:
        df = pd.read_json(filepath)
        print(f"Loaded {len(df)} stories from {filepath}")
    except Exception as e:
        print("Error loading JSON file:", e)
        return
    before = len(df)
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)}")

    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}")

    df["title"] = df["title"].str.strip()

    output_file = "data/trends_clean.csv"

    df.to_csv(output_file, index=False)

    print(f"\nSaved {len(df)} rows to {output_file}")

    print("\nStories per category:")
    print(df["category"].value_counts())


if __name__ == "__main__":
    main()