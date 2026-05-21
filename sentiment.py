import streamlit as st
import random

# Page Configuration
st.set_page_config(page_title="Sentiment Analysis System", page_icon="😊", layout="centered")

st.title("📊 Sentiment Analysis System")
st.write("Enter text below to analyze its emotional sentiment (Positive, Negative, or Neutral).")

# User Input Text Area
user_text = st.text_area("Enter your sentence/review here:", placeholder="Type something like 'I love this product!' or 'This service is terrible.'")

# Simple logic rule for demonstration/classification
def analyze_sentiment(text):
    text_lower = text.lower()
    # Basic keyword match rules
    positive_words = ['good', 'love', 'excellent', 'great', 'awesome', 'nice', 'happy', 'best', 'satisfied']
    negative_words = ['bad', 'hate', 'worst', 'terrible', 'waste', 'poor', 'sad', 'annoyed', 'disappointed']
    
    pos_count = sum(1 for word in positive_words if word in text_lower)
    neg_count = sum(1 for word in negative_words if word in text_lower)
    
    if pos_count > neg_count:
        return "Positive", "😊"
    elif neg_count > pos_count:
        return "Negative", "😡"
    else:
        return "Neutral", "😐"

if st.button("Analyze Sentiment", type="primary"):
    if user_text.strip() == "":
        st.warning("Please enter some text first!")
    else:
        result, emoji = analyze_sentiment(user_text)
        
        st.subheader("Result:")
        if result == "Positive":
            st.success(f"Sentiment: **{result}** {emoji}")
        elif result == "Negative":
            st.error(f"Sentiment: **{result}** {emoji}")
        else:
            st.info(f"Sentiment: **{result}** {emoji}")
            
        st.caption("Model processing execution completed successfully.")