from typing import List, Dict
from datetime import datetime


class ConversationManager:
    """Manages conversation history per session"""

    def __init__(self):
        # In-memory storage: session_id -> list of messages
        self.conversations: Dict[str, List[Dict]] = {}

    def add_message(self, session_id: str, role: str, content: str):
        """Add a message to conversation history"""
        if session_id not in self.conversations:
            self.conversations[session_id] = []

        message = {
            "role": role,  # "user" or "assistant"
            "content": content,
            "timestamp": datetime.utcnow().isoformat()
        }
        self.conversations[session_id].append(message)

    def get_history(self, session_id: str) -> List[Dict[str, str]]:
        """Get conversation history (without timestamps, formatted for API)"""
        if session_id not in self.conversations:
            return []

        return [
            {"role": msg["role"], "content": msg["content"]}
            for msg in self.conversations[session_id]
        ]

    def clear_history(self, session_id: str):
        """Clear conversation history for a session"""
        if session_id in self.conversations:
            del self.conversations[session_id]

    def get_all_messages(self, session_id: str) -> List[Dict]:
        """Get full conversation with timestamps"""
        return self.conversations.get(session_id, [])
