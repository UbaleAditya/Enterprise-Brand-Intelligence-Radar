import re
import nltk
from nltk.corpus import stopwords

# Download essential NLP data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = str(text).lower()
    # Remove URLs and Twitter Handles
    text = re.sub(r"(@[A-Za-z0-9]+)|(http\S+)", "", text)
    # Remove Special Characters
    text = re.sub(r"[^a-z\s]", "", text)
    # Remove Stopwords
    words = text.split()
    return " ".join([w for w in words if w not in stop_words])