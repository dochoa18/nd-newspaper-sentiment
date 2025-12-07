# Notre Dame Newspaper Sentiment Analysis

## Overview

This project compares the tone of political and public-affairs articles from two Notre Dame student newspapers:

 **The Irish Rover** & **The Observer**

With the unstructured text data from their online articles,this is the process I followed

1. Scraped text bodies from 33 articles from both newspapers around 2025 politics and current events
2. Cleaned raw HTML text
3. Conducted VADER sentiment analysis using NLTK to articles
4. Compared the sentiment distributions between the two newspapers
5. Generated visualizations and summarized differences in polarization tone

---

## Research Question

> *Do The Irish Rover and The Observer differ in overall sentiment and polarization of tone when covering political and current-events topics?*

This project does NOT try to classify articles as “liberal vs conservative.”  Rather, it focuses on the TONE (how positive/negative the language is) and how that valence is distributed across articles in each newspaper

Furthermore, I think of this project as the first step in a larger analysis of the entire newspaper landscape here at Notre Dame. It would be interetsing to find out if the bias and tone of both papers align with the opinions of the studet body. If not, then maybe a case can be made for the creation of a new student newspaper that better reflects the views of the student body.

---

## Here is my respository structure:

```text
ND-NEWSPAPER-SENTIMENT/
├── code/
│   ├── scrape.py          # Scrapes article HTML and writes data/raw/articles_raw.csv
│   ├── clean_text.py      # Cleans article text -> data/cleaned/articles_clean.csv
│   ├── sentiment.py       # Adds VADER sentiment scores -> articles_sentiment.csv
│   └── analysis.py        # Produces summary stats and plots
│
├── data/
│   ├── raw/
│   │   └── articles_raw.csv
│   └── cleaned/
│       ├── articles_clean.csv
│       └── articles_sentiment.csv
│
├── figures/
│   ├── sentiment_boxplot.png
│   └── sentiment_mean_bar.png
│
└── README.md

Explaining my process: Methods, Results, Visuals, Interpretation, High level summary step by step, Some limitations, Conclusion


Methods

* Scraping : Used requests and BeautifulSoup to get article title, date, raw text, and source label from a set of URLs coming from irishrover.net and ndsmcobserver.com . This raw data was saved into a CSV file. Found at data/raw/articles_raw.csv in the repository

* Cleaning: using clean_text.py I cleaned the text by lowercasing the entire raw text, collpasing multiple whitespaces, got ride of non content characters, and added char_count as a sanity check. This cleaned data was saved to data/cleaned/articles_clean.csv i the repository

* Sentiment Analysis: using NLTK's Vader lexicon aka SentimentIntensityAnalyzer to score each article's text for positive, negative, neutral, and compound sentiment. When doing this, I ran sanity checks to verify that all compound values were valid, that VADER reacted ccorrecly to sentences, and to inspect the top 5 most intense articles by sentiment.
This data was saved to data/cleaned/articles_sentiment.csv in the repository

* Visual Analysis : throughout the process, I created two visualizations in the form of 1 a boxplot the compared the fll sentimient distribution for each newspaper and 2 a mean bar plot with standard deviation errors bars. 
This was saved to figures/sentiment_boxplot.png and figures/sentiment_mean_bar.png in the repository


Results
The descriptive statistics: 

Irish Rover: 
count : 16
mean compound : ~0.375
std dev : 0.92 
median : ~0.97
min: -0.9996
max: 0.9987

Obeserver:
count : 17
mean compound : ~0.368
std dev : 0.81
median : ~0.84
min : ~0.9954
max : 0.9994

On average, the data indicates that both papers are slightly positive on average, and they both include extremely negative and extremely positive articles.

Visual Findings:
Boxplot: The Irish Rover has a wider spread of sentiment scores, with more extreme negative and positive articles. The Observer's scores are more tightly clustered around the mean, indicating less extreme polarization overall. 

Bar Plot: The mean sentiment scores for both newspapers are very similar, with The Irish Rover slightly higher. However, the standard deviation bars show that The Irish Rover has a larger variability in sentiment scores compared to The Observer.


Interpretation
* Polarization: The sentiment distrubutions suggest tone polarization. I found that studies tend to either be stronggly negative or strognly positive as opposed to neutral. This was especially true for The Irish Rover, which was the more polarized paper of the two swinging heavily to both extremes. On the other hand, The Obrsever is consitently more positive, though there were still negative outliers. 

* Political Bias : When explaining what my analysis found, it is crucial that I specify that this project does not measure ideaology, but rather tone. That said, measuring tone is important because it results can help us understand how certain political topics ar framed with strong emotional language in both papers. In general, negative sentiment is associated with events such as assasination events, immigration enforcement issues, and campus controversies. On the other hand, positive sentiment is associated with articles about public figures, research breakthroughs, and scholarly reflections. 
That said, VADER does NOT know politics, tone is not the same as ideology. To measure ideological bias, we would have to do some topic labeling, manual reading, and be working with a larger dataset. 

High level summary of production: 
# Installing dependencies
pip install requests beautifulsoup4 pandas nltk matplotlib seaborn
# scrape articles
python code/scrape.py
# clean text
python code/clean_text.py
# analysis
python code/sentiment.py
# visualizations
python code/analysis.py


Some limitations
* sample size: although 33 articles is decent amount, a larger data set would allow us to paint a clearer picture of the tone across papers. Additionally, it would allow us to look at trends over time which we are not able to see with the current sample size. 
* VADER: VADER is lexicon-based, which means that although we are able to interpret tone well, VADER does not do well with political nuance. 
* As we mentioned, sentiment is not ideaology: this project does not classify articles as left vs right but rather measures tone. If I were to do this project better, I would want to include some manual labeling of articles to see how tone and ideaology interact. 


Conclusion
In conclusion, this sentiment analysis of Notre Dame's student newspapers, The Irish Rover and The Observer, reveals that both papers use emotionally charged language when covering politics. On average, both papers are slightly positive in tone, but The Irish Rover exhibits greater polarization with more extreme positive and negative articles. On the other hand, The Observer maintains a more consistent positive tone with less variability. 
Although tone analysis isa good start, I would want to do a deeper and more strucutred analysis to examine ideological bias in each of the papers' work. 