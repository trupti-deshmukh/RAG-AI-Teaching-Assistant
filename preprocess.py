import requests
import os
import json
import numpy as np
import pandas as pd
import joblib
from sklearn.metrics.pairwise import cosine_similarity


#for read chunks from jsons, create embeddings, and save to a database (embeddings.joblib)
def create_embedding(text_list):
    """Sends a list of strings to Ollama and returns a list of embeddings."""
    try:
        # Using 'nomic-embed-text' as it is more stable than bge-m3 for most users
        r = requests.post("http://localhost:11434/api/embed", json={
            "model": "nomic-embed-text",
            "input": text_list
        })
        
        if r.status_code != 200:
            print(f"--- API Error: {r.status_code} - {r.text} ---")
            return None

        return r.json().get("embeddings")
    except requests.exceptions.ConnectionError:
        print("--- Error: Could not connect to Ollama. Is it running? ---")
        return None

# 1. Setup paths
folder_path = "jsons"
my_dicts = []
chunk_id = 0

# 2. Check if the folder exists
if not os.path.exists(folder_path):
    print(f"Error: The folder '{folder_path}' does not exist.")
    jsons = []
else:
    # Get only .json files
    jsons = [f for f in os.listdir(folder_path) if f.endswith(".json")]

# 3. Process each file
for json_file in jsons:
    file_path = os.path.join(folder_path, json_file)
    
    print(f"Processing: {json_file}")
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = json.load(f)
        
        # FIX: Ensure we have a list of chunks
        chunks = content.get('chunks', [])
        if not chunks:
            print(f"  Skipping {json_file}: No 'chunks' key found.")
            continue

        # FIX: Clean text to prevent NaN/Null errors
        # Replaces empty strings or whitespace-only strings with "empty_chunk"
        text_data = []
        for c in chunks:
            val = str(c.get('text', '')).strip()
            text_data.append(val if val else "empty_chunk")

        # 4. Get Embeddings
        embeddings = create_embedding(text_data)
        
        if embeddings:
            # Match embeddings back to their chunks
            for i, chunk in enumerate(chunks):
                chunk['chunk_id'] = chunk_id
                if i < len(embeddings):
                    chunk['embedding'] = embeddings[i]
                
                chunk_id += 1
                my_dicts.append(chunk)
            print(f"  Success: Generated {len(embeddings)} embeddings.")
        else:
            print(f"  Failed: Could not get embeddings for {json_file}.")

    except Exception as e:
        print(f"  Error reading {json_file}: {e}")



# 5. Output to DataFrame
if my_dicts:
    df = pd.DataFrame.from_records(my_dicts)
    joblib.dump(df, 'embeddings.joblib')
#save this data frame
    # Example: model is a trained scikit-learn model
# filename = 'my_model.joblib'
    print("\n--- Final Data Preview ---")
    print(df.head())
    # Save the result so you don't lose it
    df.to_csv("processed_embeddings.csv", index=False)
    print("\nSaved result to processed_embeddings.csv")
else:
    print("\nNo data was successfully processed.")



