import os
from dotenv import load_dotenv
#from google import genai
from prompts import create_network_prompt
from AI_helper import ask_gemini
from retriever import find_knowledge

load_dotenv()
""" 
api_key = os.getenv("GEMINI_API_KEY")

print("API key loaded:", api_key is not None)

client = genai.Client(api_key=api_key)
"""

query = input("Enter a network command or a network problem  ")

knowledge = find_knowledge(query)

prompt = create_network_prompt(query, knowledge)

answer = ask_gemini(prompt)

print(answer)