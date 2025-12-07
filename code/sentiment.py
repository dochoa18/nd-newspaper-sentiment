import os
import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# vader and data paths
nltk.download("vader_lexicon")
CLEAN_PATH = os.path.join("data", "cleaned", "articles_clean.csv")
SENT_PATH = os.path.join("data", "cleaned", "articles_sentiment.csv")


def sanity_check_vader():
    """sanity check to see if VADER behaves reasonably."""
    sia = SentimentIntensityAnalyzer()
    examples = {
        "very_positive": "This is absolutely wonderful, inspiring, and amazing.",
        "very_negative": "This is horrible, disgusting, and a complete disaster.",
        "neutral": "The meeting took place on Monday and lasted two hours."
    }
    print("\nVADER sanity check on toy examples:")
    for label, text in examples.items():
        scores = sia.polarity_scores(text)
        print(f"{label}: {text}")
        print(f"  -> {scores}")


def main():
    # use cleaned data
    df = pd.read_csv(CLEAN_PATH)
    print(f" {len(df)} and {CLEAN_PATH}")

    # VADER
    sia = SentimentIntensityAnalyzer()

    # sentiment on all cleaned text
    scores = df["text_clean"].apply(sia.polarity_scores)
    scores_df = scores.apply(pd.Series)  # columns: neg, neu, pos, compound

    # add sentiment scores to dataframe
    df = pd.concat([df, scores_df], axis=1)

    # double check work
    if df["compound"].isna().any():
        raise ValueError("Some compound sentiment scores are NaN – something went wrong.")
    outside_range = ~df["compound"].between(-1, 1)
    if outside_range.any():
        raise ValueError("Some compound scores are outside [-1, 1], which should never happen.")

    print("\nOverall compound sentiment summary:")
    print(df["compound"].describe())

    print("\nCompound sentiment summary by source:")
    print(df.groupby("source")["compound"].describe())

    print("\nMost negative articles (by compound):")
    print(
        df[["source", "title", "compound"]]
        .sort_values("compound")
        .head(5)
        .to_string(index=False)
    )

    print("\nMost positive articles (by compound):")
    print(
        df[["source", "title", "compound"]]
        .sort_values("compound", ascending=False)
        .head(5)
        .to_string(index=False)
    )

    # save file with new sentiment scores added
    df.to_csv(SENT_PATH, index=False)
    print(f"\nSaved sentiment scores for {len(df)} rows to {SENT_PATH}")

    # checking work 
    sanity_check_vader()

#final
if __name__ == "__main__":
    main()
