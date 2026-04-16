# ===============================
# TASK 4: SENTIMENT ANALYSIS
# ===============================

# Import libraries
import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt

# Load dataset (FIXED PATH)
df = pd.read_csv(r"C:\Users\haris\Downloads\archive (1)\imdb_top_1000.csv", encoding='latin1')

# Show data
print("Dataset:")
print(df.head())

# Function to get sentiment
def get_sentiment(text):
    analysis = TextBlob(str(text))
    if analysis.sentiment.polarity > 0:
        return "Positive"
    elif analysis.sentiment.polarity == 0:
        return "Neutral"
    else:
        return "Negative"

# Apply sentiment analysis (FIXED COLUMN)
df["Sentiment"] = df["Overview"].apply(get_sentiment)

# Show results
print("\nSentiment Analysis Result:")
print(df[["Series_Title", "Overview", "Sentiment"]].head())

# Count sentiments
print("\nSentiment Count:")
print(df["Sentiment"].value_counts())

# ===============================
# VISUALIZATION
# ===============================

df["Sentiment"].value_counts().plot(kind='bar')
plt.title("Sentiment Analysis Result")
plt.xlabel("Sentiment")
plt.ylabel("Count")
plt.show()

# ===============================
# INSIGHTS
# ===============================

print("\nINSIGHTS:")
print("1. Movie descriptions classified into Positive, Negative, and Neutral.")
print("2. Majority sentiment identified from dataset.")
print("3. Useful for analyzing audience perception.")