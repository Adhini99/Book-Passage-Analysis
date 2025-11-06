"""
Streamlit App: Book Passage Analyzer
------------------------------------
Author: Adhini Nasarin P S

Analyzes a book passage and outputs:
1. Total number of words
2. Predominant emotion conveyed
3. 2–3 possible books the passage might belong to
4. A short summary (2–3 sentences)
"""

import re
import streamlit as st
from textblob import TextBlob

# ---------------------- FUNCTIONS ----------------------

def count_words(passage: str) -> int:
    """Return total number of words in the passage."""
    words = re.findall(r'\b\w+\b', passage)
    return len(words)


def analyze_emotion(passage: str) -> str:
    """Analyze predominant emotion using TextBlob polarity."""
    blob = TextBlob(passage)
    polarity = blob.sentiment.polarity

    if polarity > 0.4:
        return "😊 Joy / Inspiration / Hope"
    elif polarity < -0.4:
        return "😢 Sadness / Anger / Despair"
    elif -0.4 <= polarity <= 0.1:
        return "😐 Neutral / Reflective"
    else:
        return "😶 Mixed Emotions"


def guess_possible_books(passage: str) -> list:
    """Guess 2–3 possible books based on keywords and tone."""
    text = passage.lower()
    possible = []

    if any(k in text for k in ["dream", "destiny", "soul", "journey", "shepherd", "universe"]):
        possible.append("The Alchemist by Paulo Coelho")

    if any(k in text for k in ["meaning", "suffering", "freedom", "purpose", "life", "hope"]):
        possible.append("Man’s Search for Meaning by Viktor Frankl")

    if any(k in text for k in ["justice", "race", "child", "innocence", "father", "town"]):
        possible.append("To Kill a Mockingbird by Harper Lee")

    if any(k in text for k in ["stars", "child", "planet", "friend", "fox", "heart"]):
        possible.append("The Little Prince by Antoine de Saint-Exupéry")

    if not possible:
        possible = ["Could not determine confidently. Possibly a reflective or philosophical work."]

    return possible


def summarize_passage(passage: str) -> str:
    """Return a short 2–3 sentence summary."""
    blob = TextBlob(passage)
    sentences = blob.sentences
    summary = " ".join(str(s) for s in sentences[:3])
    if len(sentences) > 3:
        summary += " ..."
    return summary.strip()


# ---------------------- STREAMLIT UI ----------------------

st.set_page_config(page_title="📚 Book Passage Analyzer", layout="centered")

st.title("📖 Book Passage Emotion & Source Analyzer")
st.write("Paste a short passage from any book below and click **Analyze Passage**.")

# Input box
passage = st.text_area("Enter your passage here:", height=200)

# Analyze button
if st.button("🔍 Analyze Passage"):
    if passage.strip():
        with st.spinner("Analyzing... Please wait..."):
            word_count = count_words(passage)
            emotion = analyze_emotion(passage)
            books = guess_possible_books(passage)
            summary = summarize_passage(passage)

        st.success("✅ Analysis Complete!")

        st.subheader("📊 Results")
        st.write(f"**Total Words:** {word_count}")
        st.write(f"**Predominant Emotion:** {emotion}")

        st.write("**🎯 Possible Books:**")
        for b in books:
            st.markdown(f"- {b}")

        st.write("**📝 Summary:**")
        st.info(summary)

    else:
        st.warning("Please enter a passage before analyzing.")

st.markdown("---")
st.caption("Developed by Adhini Nasarin P S | Streamlit + TextBlob | © 2025")
