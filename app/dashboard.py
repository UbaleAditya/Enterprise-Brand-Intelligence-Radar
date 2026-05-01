import sys
import os
import sqlite3
import pandas as pd
import streamlit as st
import joblib
import plotly.express as px

# --- 1. PATH BRIDGE ---
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.preprocessing import clean_text

# --- 2. LOAD AI ASSETS ---
try:
    model = joblib.load("models/sentiment_model.pkl")
    vectorizer = joblib.load("models/vectorizer.pkl")
except Exception as e:
    st.error(f"⚠️ Model assets not found! Run 'python src/train.py' first.")

# --- 3. UI CONFIGURATION ---
st.set_page_config(page_title="Hybrid Brand Intelligence", layout="wide")
st.title("🛡️ Enterprise Hybrid Intelligence System")

# --- 4. DATA SOURCE SELECTION ---
st.sidebar.title("Data Controls")
data_source = st.sidebar.radio("Select Data Source:", ("Live Database", "Manual CSV Upload"))

def load_db_data():
    conn = sqlite3.connect('data/brand_intelligence.db')
    df = pd.read_sql("SELECT * FROM feedback", conn)
    conn.close()
    return df

# Initialize dataframe
df = pd.DataFrame()

if data_source == "Manual CSV Upload":
    uploaded_file = st.sidebar.file_uploader("Upload Market Data", type="csv")
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
else:
    if st.sidebar.button('🔄 Refresh Database'):
        st.rerun()
    df = load_db_data()

# --- 5. PROCESSING & INTELLIGENCE ---
if not df.empty:
    with st.spinner('AI Engine processing feedback...'):
        # Ensure the column exists for the AI to read
        input_col = 'Raw_Text' if 'Raw_Text' in df.columns else df.columns[0]
        df['Sentiment'] = model.predict(vectorizer.transform(df[input_col].apply(clean_text)))

    # --- EXECUTIVE METRICS ---
    neg_df = df[df['Sentiment'] == 'negative']
    
    if not neg_df.empty:
        worst_cat = neg_df['Category'].value_counts().idxmax()
        
        m1, m2, m3 = st.columns(3)
        m1.metric("Current Priority", worst_cat, delta="- Critical", delta_color="inverse")
        m2.metric("Negative Mentions", len(neg_df))
        m3.metric("Data Source", data_source)

        st.divider()

        # --- STRATEGIC ACTION PLAN ---
        st.header("💡 Strategic Action Plan")
        st.warning(f"### **Urgent Intervention Required in: {worst_cat}**")
        
        strategies = {
            'Delivery': "📍 **Action:** Re-allocate riders to high-delay zones and issue discount codes.",
            'Price': "💰 **Action:** Competitor pricing spike detected. Launch a 'Value Pack' campaign.",
            'Product Quality': "🛠️ **Action:** Alert QA/Manufacturing teams. Halt social media ads.",
            'Customer Service': "📞 **Action:** Increase support staffing and deploy the AI triage chatbot.",
            'UI/UX': "📱 **Action:** Critical bug reported. Alert DevOps for emergency hotfix."
        }
        st.info(strategies.get(worst_cat, "Monitor departmental trends closely."))

    # --- VISUAL REPORTING ---
    st.divider()
    st.subheader("📊 Comparative Sentiment Performance")
    df_grouped = df.groupby(['Category', 'Sentiment']).size().reset_index(name='Count')
    fig = px.bar(
        df_grouped, x="Category", y="Count", color="Sentiment", barmode="group",
        color_discrete_map={'positive':'#2ecc71', 'negative':'#e74c3c', 'neutral':'#f1c40f'},
        text_auto=True, title=f"Sentiment Analysis: {data_source}"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Please select a data source or upload a file to begin analysis.")