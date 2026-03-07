import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Embedding
import numpy as np

# Dummy data: texts to summaries (shorten by avg words)
texts = np.array([np.random.rand(100) for _ in range(10)])  # Embeddings placeholder
summaries = texts[:, :20]  # Fake shorten

model = Sequential([
    Dense(64, activation='relu', input_shape=(100,)),
    Dense(20, activation='sigmoid')
])
model.compile(optimizer='adam', loss='mse')
model.fit(texts, summaries, epochs=10)

def summarize(text):  # Real: use len-based
    emb = np.random.rand(1,100)  # GloVe placeholder
    return "Summary: " + text[:50] + "... Keep it up!"  # Feedback

print(summarize("Long math text..."))