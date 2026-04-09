from flask import Flask, request, jsonify, render_template
import pandas as pd
from sentence_transformers import SentenceTransformer
import faiss
import pickle
import numpy as np

app = Flask(__name__)

# 🔹 Load CSV and embeddings
df = pd.read_csv('aix_data.csv')  # your CSV
with open('model.pkl', 'rb') as f:  # pickle embeddings
    question_embeddings = pickle.load(f)

# 🔹 Load FAISS index
dimension = question_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(question_embeddings))

# 🔹 Load SentenceTransformer for query 
model = SentenceTransformer('all-MiniLM-L6-v2')

# 🔹 Home route
@app.route('/')
def home():
    return render_template('index.html')

# 🔹 Predict route
@app.route('/ask', methods=['POST'])
def ask():
    data = request.form.get('question')
    if not data:
        return "No question provided", 400

    query_emb = model.encode([data])
    D, I = index.search(np.array(query_emb), k=1)
    answer = df.iloc[I[0][0]]['answer']

    return answer  # <-- just return answer as plain text

if __name__ == "__main__":
    app.run(debug=True)