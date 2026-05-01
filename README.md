# 🛡️ Enterprise Brand Intelligence & Crisis Radar

An industry-ready **Hybrid Machine Learning Dashboard** designed for Executives and HR Managers to monitor brand health in real-time. This tool moves beyond simple sentiment analysis by providing **Automated Strategic Recommendations** for business departments.

## 🚀 Key Business Features
- **Hybrid Data Engine:** Seamlessly toggle between a **Live SQLite Database** connection and **Manual CSV Uploads** for ad-hoc analysis.
- **Automated Strategic Insights:** The system identifies the "Top Crisis Department" and generates an immediate **Action Plan** (e.g., logistics optimization for Delivery, or loyalty campaigns for Price).
- **Executive-Level Visuals:** Replaces cluttered charts with a **Grouped Sentiment Performance Bar Chart**, allowing for instant departmental comparison.
- **Modular Pipeline:** Professionally structured with separate modules for NLP Preprocessing, AI Training, and Dashboard UI.

## 🛠️ Technical Stack
- **Language:** Python
- **AI/ML:** Scikit-Learn (Logistic Regression + TF-IDF Vectorization)
- **NLP:** NLTK (Stopword removal, Regex cleaning)
- **Database:** SQLite3
- **Dashboard:** Streamlit & Plotly

## 📂 Project Structure
```text
├── app/
│   └── dashboard.py       # Hybrid Streamlit Dashboard
├── src/
│   ├── preprocessing.py   # NLP Cleaning Module
│   ├── train.py           # ML Training Pipeline
│   └── database_setup.py  # SQL Database Initializer
├── data/
│   └── brand_intelligence.db # Live SQLite Database
├── models/
│   ├── sentiment_model.pkl # Trained AI Brain
│   └── vectorizer.pkl      # TF-IDF Assets
└── requirements.txt       # Dependencies