from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
import pandas as pd
import numpy as np

# Load cleaned data from above
try:
    df = pd.read_csv('data.csv')  # Save df from data_setup as CSV
except FileNotFoundError:
    # Fallback for initialization if CSV doesn't exist yet
    df = pd.DataFrame({'clean_text': ['sample'], 'subject': ['math'], 'text': ['Sample question']})

# Fake difficulty labels (0=easy,1=medium); real: train on len(words)
df['difficulty'] = np.random.choice([0,1], len(df))

# Ensure clean_text has no missing values to prevent errors
df['clean_text'] = df['clean_text'].fillna('')

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df['clean_text'])
y = df['difficulty']

model = LogisticRegression()
model.fit(X, y)
print("Accuracy:", model.score(X, y))  # ~0.5 baseline

# Generate quiz: 5 questions
def gen_quiz(subject):
    subset = df[df['subject']==subject]
    if subset.empty: return "No questions found for this subject."
    questions = subset['text'].sample(min(len(subset), 5)).tolist()
    output = []
    for q in questions:
        pred = model.predict(vectorizer.transform([q]))
        output.append(f"Q: {q[:50]}... (Difficulty: {'Easy' if pred==0 else 'Medium'})")
    return "<br>".join(output)

if __name__ == "__main__":
    print(gen_quiz('math'))