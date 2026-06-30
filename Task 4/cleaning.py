import pandas as pd
import re
import nltk

# Download required NLTK data (only needs to run once)
nltk.download('stopwords')
nltk.download('punkt')

from nltk.corpus import stopwords

df = pd.read_csv('product_reviews.csv')
stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = text.lower()                          # Lowercase everything
    text = re.sub(r'[^a-z\s]', '', text)          # Remove punctuation/numbers
    words = text.split()
    words = [w for w in words if w not in stop_words]  # Remove "the", "is", "and"...
    return ' '.join(words)

df['cleaned_text'] = df['review_text'].apply(clean_text)

print("BEFORE:", df['review_text'].iloc[0])
print("AFTER: ", df['cleaned_text'].iloc[0])