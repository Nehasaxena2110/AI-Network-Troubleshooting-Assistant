import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


knowledge_files = {
    "Knowledge/bgp_troubleshooting.txt":
        "BGP troubleshooting for neighbors stuck in Idle or Active state.",

    "Knowledge/ospf_troubleshooting.txt":
        "OSPF troubleshooting for routers that cannot form neighbor adjacency.",

    "Knowledge/vlan_troubleshooting.txt":
        "VLAN troubleshooting for devices that cannot communicate because of incorrect VLAN or trunk configuration."
}


filenames = list(knowledge_files.keys())
descriptions = list(knowledge_files.values())


result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=descriptions
)


embeddings_data = {}

for i, embedding in enumerate(result.embeddings):
    embeddings_data[filenames[i]] = embedding.values


with open("embeddings.json", "w") as file:
    json.dump(embeddings_data, file)

print("Embeddings created and saved successfully!")