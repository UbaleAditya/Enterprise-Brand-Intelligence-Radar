import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from preprocessing import clean_text
import os

# Load & Clean
df = pd.read_csv('data/market_insights.csv')
df['Cleaned_Text'] = df['Raw_Text'].apply(clean_text)

# Vectorization
vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(df['Cleaned_Text'])
y = df['Sentiment']

# Training
model = LogisticRegression()
model.fit(X, y)

# Save
if not os.path.exists('models'): os.makedirs('models')
joblib.dump(model, 'models/sentiment_model.pkl')
joblib.dump(vectorizer, 'models/vectorizer.pkl')
print("✅ Enterprise Sentiment Model Trained!")