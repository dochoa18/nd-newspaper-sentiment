# cleaning the raw text data
import os
import re
import pandas as pd

# raw data from folder
RAW_PATH = os.path.join("data", "raw", "articles_raw.csv")
CLEAN_PATH = os.path.join("data", "cleaned", "articles_clean.csv")

def basic_clean(text: str) -> str:
    """
    Simple text cleaning:
    - lowercase
    - collapse multiple whitespace into a single space
    - strip leading/trailing spaces
    """
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def main():
    # the raw data
    df = pd.read_csv(RAW_PATH)
    print(f" {len(df)} using {RAW_PATH}")
    # getting rid of rows with no text
    before = len(df)
    df = df.dropna(subset=["text_raw"]).copy()
    after = len(df)
    print(f"Dropped {before - after} rows with missing text_raw. {after} rows remain.")
    # cleaning function
    df["text_clean"] = df["text_raw"].apply(basic_clean)
    # checking work and length of text
    df["char_count"] = df["text_clean"].str.len()
    print("character count:\n", df["char_count"].describe())
    # final step saving 'cleaned' data folder
    os.makedirs(os.path.join("data", "cleaned"), exist_ok=True)
    df.to_csv(CLEAN_PATH, index=False)
    print(f"Saved {len(df)} cleaned rows to {CLEAN_PATH}")


if __name__ == "__main__":
    main()
