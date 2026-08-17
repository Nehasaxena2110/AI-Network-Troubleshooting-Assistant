import os
import json
import math
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def cosine_similarity(a, b):
    dot_product = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(x * x for x in b))

    return dot_product / (magnitude_a * magnitude_b)


# Load saved knowledge embeddings
with open("embeddings.json", "r") as file:
    knowledge_embeddings = json.load(file)


def find_knowledge(query):

    # Generate embedding only for the user's query
    query_result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=query
    )

    query_embedding = query_result.embeddings[0].values

    best_score = -1
    best_file = ""

    # Compare query embedding with saved embeddings
    for filename, knowledge_embedding in knowledge_embeddings.items():

        score = cosine_similarity(
            query_embedding,
            knowledge_embedding
        )

        print(f"{filename} → Similarity: {score}")

        if score > best_score:
            best_score = score
            best_file = filename

    print("Best file:", best_file)
    print("Best similarity:", best_score)

    # Check relevance threshold
    if best_score < 0.60:
        return "No specific network knowledge was found for this query."

    # Load the selected knowledge file
    with open(best_file, "r") as file:
        return file.read()