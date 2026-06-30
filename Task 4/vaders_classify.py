import pandas as pd
import re
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Step 1: Load the CSV file — yahi line "df" ko define karti hai
df = pd.read_csv('product_reviews.csv')

# Step 2: Setup VADER analyzer
analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']
    
    if compound >= 0.05:
        label = 'positive'
    elif compound <= -0.05:
        label = 'negative'
    else:
        label = 'neutral'
    
    return label, compound

# Step 3: Apply sentiment analysis on review text
results = df['review_text'].apply(get_sentiment)
df['predicted_sentiment'] = results.apply(lambda x: x[0])
df['sentiment_score'] = results.apply(lambda x: x[1])

# Step 4: Show results
print(df[['review_text', 'predicted_sentiment', 'sentiment_score']].head(10))
print()
print("SENTIMENT DISTRIBUTION:")
print(df['predicted_sentiment'].value_counts())

# Step 5: Check accuracy (only works if your CSV has a 'true_label' column)
if 'true_label' in df.columns:
    accuracy = (df['predicted_sentiment'] == df['true_label']).mean()
    print(f"\nModel accuracy vs true labels: {accuracy:.1%}")

# Step 6: Save results to a new CSV
df.to_csv('reviews_with_sentiment.csv', index=False)
print("\nSaved! Check reviews_with_sentiment.csv")