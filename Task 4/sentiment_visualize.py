import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re
import ast

# ── Load data ──
df = pd.read_csv('reviews_with_emotions.csv')

# emotions column was saved as text like "['joy', 'trust']" — convert back to real list
df['emotions'] = df['emotions'].apply(ast.literal_eval)

# Global style
plt.rcParams['font.size'] = 12
sns.set_style("whitegrid")

COLOR_POS = "#2E86AB"
COLOR_NEG = "#E63946"
COLOR_NEU = "#B0B0B0"
sentiment_colors = {'positive': COLOR_POS, 'negative': COLOR_NEG, 'neutral': COLOR_NEU}

# ── CHART 1: Overall sentiment distribution (donut) ──
fig, ax = plt.subplots(figsize=(7, 7))
counts = df['predicted_sentiment'].value_counts()
colors = [sentiment_colors[label] for label in counts.index]
ax.pie(counts, labels=counts.index, autopct='%1.1f%%', colors=colors,
       wedgeprops=dict(width=0.4), startangle=90)
ax.set_title('Overall sentiment breakdown of reviews')
plt.tight_layout()
plt.savefig('sentiment_overall_donut.png', dpi=150, bbox_inches='tight')
plt.show()

# ── CHART 2: Sentiment by product category ──
fig, ax = plt.subplots(figsize=(10, 6))
cross = pd.crosstab(df['product_category'], df['predicted_sentiment'], normalize='index') * 100
cross = cross[['positive', 'neutral', 'negative']]
cross.plot(kind='barh', stacked=True, color=[COLOR_POS, COLOR_NEU, COLOR_NEG], ax=ax)
ax.set_title('Sentiment breakdown by product category')
ax.set_xlabel('Percentage of reviews')
ax.legend(title='Sentiment', bbox_to_anchor=(1.02, 1), loc='upper left')
plt.tight_layout()
plt.savefig('sentiment_by_category.png', dpi=150, bbox_inches='tight')
plt.show()

# ── CHART 3: Sentiment score distribution ──
fig, ax = plt.subplots(figsize=(9, 5.5))
ax.hist(df['sentiment_score'], bins=30, color=COLOR_POS, edgecolor='white')
ax.axvline(0, color='black', linestyle='--', linewidth=1)
ax.set_title('Distribution of sentiment scores (-1 = very negative, +1 = very positive)')
ax.set_xlabel('Sentiment score')
ax.set_ylabel('Number of reviews')
plt.tight_layout()
plt.savefig('sentiment_score_distribution.png', dpi=150, bbox_inches='tight')
plt.show()

# ── CHART 4: Word clouds — positive vs negative ──
def clean_for_wordcloud(text):
    text = str(text).lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

positive_text = ' '.join(df[df['predicted_sentiment'] == 'positive']['review_text'].apply(clean_for_wordcloud))
negative_text = ' '.join(df[df['predicted_sentiment'] == 'negative']['review_text'].apply(clean_for_wordcloud))

fig, axes = plt.subplots(1, 2, figsize=(16, 7))
wc_pos = WordCloud(width=600, height=400, background_color='white', colormap='Greens').generate(positive_text)
wc_neg = WordCloud(width=600, height=400, background_color='white', colormap='Reds').generate(negative_text)

axes[0].imshow(wc_pos)
axes[0].set_title('Most common words — positive reviews')
axes[0].axis('off')

axes[1].imshow(wc_neg)
axes[1].set_title('Most common words — negative reviews')
axes[1].axis('off')

plt.tight_layout()
plt.savefig('sentiment_wordclouds.png', dpi=150, bbox_inches='tight')
plt.show()

# ── CHART 5: Emotion frequency bar chart ──
all_emotions = [e for emotions_list in df['emotions'] for e in emotions_list if e != 'none']
emotion_counts = Counter(all_emotions)

fig, ax = plt.subplots(figsize=(9, 5.5))
emotion_series = pd.Series(emotion_counts).sort_values(ascending=True)
ax.barh(emotion_series.index, emotion_series.values, color=COLOR_POS)
ax.set_title('Which emotions appear most often in reviews?')
ax.set_xlabel('Number of mentions')
plt.tight_layout()
plt.savefig('emotion_frequency.png', dpi=150, bbox_inches='tight')
plt.show()

print("All 5 charts saved successfully!")