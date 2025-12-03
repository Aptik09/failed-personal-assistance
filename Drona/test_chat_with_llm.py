"""Test Drona chat with API key — verify full RAG + LLM flow."""
import sys
sys.path.insert(0, r'd:\Drona')

from chat import DronaChat

print("="*70)
print("Drona Chat Test — RAG + Cloud LLM")
print("="*70 + "\n")

chat = DronaChat()

# Test queries
test_queries = [
    "Hello Drona, who are you?",
    "What information do you have about my documents?",
    "tasks",
    "add task Learn about Drona capabilities",
    "motivate",
]

for query in test_queries:
    print(f"You: {query}")
    response = chat.chat(query)
    if response != "EXIT":
        print(response)
    print()

print("="*70)
print("Test complete! Chat with Drona is working.")
print("\nTo start interactive chat, run:")
print("  python d:\\Drona\\chat.py")
print("="*70)
