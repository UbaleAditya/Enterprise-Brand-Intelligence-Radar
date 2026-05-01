import pandas as pd
import random
import os

categories = ['Price', 'Customer Service', 'Product Quality', 'Delivery', 'UI/UX']
templates = {
    'positive': ["Best delivery speed ever!", "Super affordable", "High quality material", "Great support team", "Smooth app UI"],
    'negative': ["Delivery was 3 hours late", "Too expensive", "Poor quality", "Customer service was rude", "App keeps crashing"],
    'neutral': ["Standard delivery time", "Price is okay", "Average quality", "Support was fine", "UI is decent"]
}

data = []
for _ in range(1500):
    sentiment = random.choice(['positive', 'negative', 'neutral'])
    category = random.choice(categories)
    text = random.choice(templates[sentiment])
    data.append([text, category, sentiment])

if not os.path.exists('data'): os.makedirs('data')
df = pd.DataFrame(data, columns=['Raw_Text', 'Category', 'Sentiment'])
df.to_csv('data/market_insights.csv', index=False)
print("✅ 1500 rows of Market Data generated at data/market_insights.csv")