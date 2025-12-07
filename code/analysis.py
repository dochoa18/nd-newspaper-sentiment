import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# the data paths
DATA_PATH = os.path.join("data", "cleaned", "articles_sentiment.csv")
FIG_DIR = "figures"


def main():
    print("")
    df = pd.read_csv(DATA_PATH)
    # quick check
    print("Rows:", len(df))
    print("\nCompound sentiment by source:")
    print(df.groupby("source")["compound"].describe())
    # figures folder check
    os.makedirs(FIG_DIR, exist_ok=True)

    # boxplot of distribution of compound by source
    plt.figure(figsize=(6, 4))
    sns.boxplot(x="source", y="compound", data=df)
    plt.title("VADER compound sentiment by newspaper")
    plt.xlabel("Newspaper")
    plt.ylabel("Compound sentiment (-1 to 1)")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "sentiment_boxplot.png"))
    plt.close()

    # bar plot of mean sentiment by source with error bars aka std
    summary = df.groupby("source")["compound"].agg(["mean", "std"]).reset_index()

    plt.figure(figsize=(6, 4))
    plt.bar(summary["source"], summary["mean"], yerr=summary["std"], capsize=5)
    plt.title("Mean VADER compound sentiment by newspaper")
    plt.xlabel("Newspaper")
    plt.ylabel("Mean compound sentiment")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "sentiment_mean_bar.png"))
    plt.close()

    print(f"\nSaved plots to {FIG_DIR}/sentiment_boxplot.png and {FIG_DIR}/sentiment_mean_bar.png")

# final
if __name__ == "__main__": 
    main()