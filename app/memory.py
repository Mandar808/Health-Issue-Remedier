from collections import deque

class ConversationMemory:

    def __init__(self, max_messages=6):
        self.messages = deque(maxlen=max_messages)

    def add(self, role, content):
        self.messages.append(
            {
                "role": role,
                "content": content
            }
        )

    def get_context(self):

        history = ""

        for msg in self.messages:
            history += f"{msg['role']}: {msg['content']}\n"

        return history

    def clear(self):
        self.messages.clear()


memory = ConversationMemory()