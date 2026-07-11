from app.chatbot import ask
from app.memory import memory

print("=" * 70)
print(" Health Issue Remedier ")
print("=" * 70)

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    if question.lower() == "clear":
        memory.clear()
        print("\nConversation cleared.")
        continue

    print("\nAI:\n")

    print(ask(question))