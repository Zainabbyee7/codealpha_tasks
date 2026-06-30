import pandas as pd
import numpy as np
import random

np.random.seed(42)

positive_templates = [
    "Absolutely love this product! Works perfectly and arrived fast.",
    "Great quality for the price, highly recommend to everyone.",
    "Exceeded my expectations, will definitely buy again.",
    "Amazing customer service and the product is fantastic.",
    "Best purchase I've made this year, super happy with it.",
    "Excellent build quality and super easy to use.",
    "This made my life so much easier, totally worth it.",
    "Five stars! Fast delivery and excellent packaging too.",
]

negative_templates = [
    "Terrible product, broke after two days of use.",
    "Waste of money, do not recommend this at all.",
    "Very disappointed, quality is much worse than expected.",
    "Customer service was rude and unhelpful when I complained.",
    "Arrived damaged and the return process was a nightmare.",
    "Does not work as advertised, completely useless.",
    "Worst purchase ever, asking for a refund immediately.",
    "Poor quality materials, fell apart within a week.",
]

neutral_templates = [
    "The product is okay, does what it says but nothing special.",
    "Average quality, met my basic expectations.",
    "It works fine, no major issues but nothing impressive either.",
    "Delivery took a while but the product itself is decent.",
    "Not bad, not great, just an average product overall.",
    "It's fine for the price, wouldn't call it amazing though.",
    "Does the job, although I expected slightly better quality.",
    "Reasonable product for everyday use, nothing extraordinary.",
]

categories = ['Electronics', 'Home & Kitchen', 'Clothing', 'Beauty', 'Sports', 'Books']

n = 1500
data = []

for i in range(n):
    sentiment_type = np.random.choice(['positive', 'negative', 'neutral'], p=[0.45, 0.25, 0.30])
    
    if sentiment_type == 'positive':
        text = random.choice(positive_templates)
    elif sentiment_type == 'negative':
        text = random.choice(negative_templates)
    else:
        text = random.choice(neutral_templates)
    
    data.append({
        'review_id': i + 1,
        'product_category': random.choice(categories),
        'review_text': text,
        'rating': {'positive': random.choice([4,5]), 
                   'negative': random.choice([1,2]), 
                   'neutral': 3}[sentiment_type],
        'true_label': sentiment_type  # We'll compare our model against this later
    })

df = pd.DataFrame(data)
df.to_csv('product_reviews.csv', index=False)
print(f"Created {len(df)} reviews!")
print(df.head())