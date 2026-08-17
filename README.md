# AI-Powered Network Troubleshooting Assistant

A Python-based AI application that helps explain and troubleshoot networking problems using Google's Gemini API and semantic search.

## Features

- Explains network troubleshooting problems using AI
- Supports BGP, OSPF, and VLAN troubleshooting knowledge
- Uses Gemini embeddings for semantic search
- Uses cosine similarity to identify relevant knowledge
- Applies a similarity threshold to avoid irrelevant matches
- Retrieves the most relevant knowledge file automatically
- Uses Gemini AI to generate beginner-friendly responses

## How It Works

User Query
↓
Generate Query Embedding
↓
Compare with Stored Knowledge Embeddings
↓
Cosine Similarity
↓
Select Most Relevant Knowledge
↓
Check Similarity Threshold
↓
Load Knowledge File
↓
Send Context to Gemini
↓
Generate AI Response

## Project Structure

```text
AI_Network_Command_Explainer/
│
├── Knowledge/
│   ├── bgp_troubleshooting.txt
│   ├── ospf_troubleshooting.txt
│   └── vlan_troubleshooting.txt
│
├── main.py
├── AI_helper.py
├── prompts.py
├── retriever.py
├── create_embeddings.py
├── embeddings.json
├── requirements.txt
├── .gitignore
└── README.md