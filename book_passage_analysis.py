"""
Enhanced Book Passage Analyzer
------------------------------
Author: Adhini Nasarin P S

This script analyzes a given book passage and provides:
1. Total number of words
2. Predominant emotion conveyed
3. 2–3 possible books the passage might belong to
4. A short summary (2–3 sentences)
"""

import re
from textblob import TextBlob

# ---------------------- MODULES ----------------------

def count_words(passage: str) -> int:
    """Return total number of words in the passage."""
    words = re.findall(r'\b\w+\b', passage)
    return len(words)


def analyze_emotion(passage: str) -> str:
    """
    Analyze predominant emotion based on TextBlob polarity.
    Polarity: [-1.0, 1.0] (negative → sad/angry, positive → joyful/hopeful)
    """
    blob = TextBlob(passage)
    polarity = blob.sentiment.polarity

    if polarity > 0.4:
        return "Joy / Inspiration / Hope"
    elif polarity < -0.4:
        return "Sadness / Anger / Despair"
    elif -0.4 <= polarity <= 0.1:
        return "Neutral / Reflective"
    else:
        return "Mixed Emotions"


def guess_possible_books(passage: str) -> list:
    """
    Guess 2-3 possible books based on keywords and tone.
    """
    text = passage.lower()
    possible = []

    # The Alchemist
    if any(k in text for k in ["dream", "destiny", "soul", "journey", "shepherd", "universe"]):
        possible.append("The Alchemist by Paulo Coelho")

    # Man’s Search for Meaning
    if any(k in text for k in ["meaning", "suffering", "freedom", "purpose", "life", "hope"]):
        possible.append("Man’s Search for Meaning by Viktor Frankl")

    # To Kill a Mockingbird
    if any(k in text for k in ["justice", "race", "child", "innocence", "father", "town"]):
        possible.append("To Kill a Mockingbird by Harper Lee")

    # The Little Prince
    if any(k in text for k in ["stars", "child", "planet", "friend", "fox", "heart"]):
        possible.append("The Little Prince by Antoine de Saint-Exupéry")

    # Default fallback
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


def analyze_passage(passage: str):
    """Main function."""
    print("\n================= BOOK PASSAGE ANALYSIS =================\n")
    print(f"Passage:\n{passage}\n")

    word_count = count_words(passage)
    emotion = analyze_emotion(passage)
    books = guess_possible_books(passage)
    summary = summarize_passage(passage)

    print("----------------------------------------------------------")
    print(f"Total Words: {word_count}")
    print(f"Predominant Emotion: {emotion}")
    print("Possible Books:")
    for b in books:
        print(f"  - {b}")
    print("----------------------------------------------------------")
    print("Summary:")
    print(summary)
    print("==========================================================\n")


if __name__ == "__main__":
    passage = """The boy’s heart swelled with hope. He had left his home in search of treasure,
believing that dreams were the language of the soul. The desert was vast, but he felt
the universe guiding him toward his destiny."""
    
    analyze_passage(passage)

