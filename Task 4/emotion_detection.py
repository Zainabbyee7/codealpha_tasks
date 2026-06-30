import pandas as pd
from collections import Counter

# ── Load the file that already has sentiment results ──
df = pd.read_csv('reviews_with_sentiment.csv')

# ── Simple emotion lexicon (keyword-based) ──
emotion_words = {
    'joy': ['happy', 'love', 'great', 'excellent', 'amazing', 'fantastic', 'wonderful', 'best'],
    'anger': ['angry', 'furious', 'terrible', 'worst', 'hate', 'awful', 'rude', 'unacceptable'],
    'sadness': ['disappointed', 'sad', 'unhappy', 'regret', 'unfortunate', 'poor','not','n\'t'],
    'fear': ['worried', 'concerned', 'nervous', 'scared', 'risky', 'unreliable'],
    'trust': ['reliable', 'recommend', 'trust', 'quality', 'genuine', 'authentic'],
    'surprise': ['unexpected', 'surprised', 'shocked', 'wow', 'unbelievable'],
}

def detect_emotions(text):
    text_lower = str(text).lower()
    detected = []
    for emotion, words in emotion_words.items():
        if any(word in text_lower for word in words):
            detected.append(emotion)
    return detected if detected else ['none']

# ── Apply emotion detection on the ORIGINAL review text ──
df['emotions'] = df['review_text'].apply(detect_emotions)

# ── Count how often each emotion appears across ALL reviews ──
all_emotions = [emotion for emotions_list in df['emotions'] for emotion in emotions_list]
emotion_counts = Counter(all_emotions)

print("EMOTION FREQUENCY ACROSS ALL REVIEWS:")
for emotion, count in emotion_counts.most_common():
    print(f"  {emotion}: {count}")

print()

# ── Bonus: which emotion is most common per sentiment type? ──
print("EMOTIONS BY SENTIMENT CATEGORY:")
for sentiment in ['positive', 'negative', 'neutral']:
    subset = df[df['predicted_sentiment'] == sentiment]
    sub_emotions = [e for emotions_list in subset['emotions'] for e in emotions_list if e != 'none']
    top3 = Counter(sub_emotions).most_common(3)
    print(f"  {sentiment}: {top3}")

# ── Save the file with emotions added ──
df.to_csv('reviews_with_emotions.csv', index=False)
print("\nSaved! Check reviews_with_emotions.csv")