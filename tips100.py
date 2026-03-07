import nltk
from collections import Counter

def get_tips(text):
    tokens = nltk.word_tokenize(text.lower())
    keywords = [w for w in tokens if len(w)>4]  # Top 5
    tips = [f"Review {k} daily." for k in keywords[:3]]
    return tips

print(get_tips("Photosynthesis uses chlorophyll..."))