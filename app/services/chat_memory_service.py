class ChatMemoryService:

    def __init__(self):

        self.memory = {}

    def save_message(
        self,
        session_id: str,
        role: str,
        content: str
    ) -> None:

        if session_id not in self.memory:

            self.memory[session_id] = []

        self.memory[session_id].append({
            "role": role,
            "content": content
        })

    def get_messages(
        self,
        session_id: str
    ) -> list:

        return self.memory.get(
            session_id,
            []
        )