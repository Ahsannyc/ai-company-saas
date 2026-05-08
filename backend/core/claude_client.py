import os
from typing import List, Dict
from anthropic import Anthropic


class ClaudeClient:
    """Wrapper around Anthropic SDK for chat interactions"""

    def __init__(self, api_key: str = None, model: str = "claude-haiku-4-5-20251001"):
        self.api_key = api_key or os.getenv('ANTHROPIC_API_KEY')
        self.model = model
        self.client = Anthropic(api_key=self.api_key)

    def chat(self, system_prompt: str, messages: List[Dict[str, str]], user_input: str = None) -> str:
        """
        Send a message to Claude and get a response.

        Args:
            system_prompt: The system prompt (behavior instructions for the agent)
            messages: Conversation history as list of dicts with 'role' and 'content'
            user_input: New user message (if provided, appended to messages)

        Returns:
            Claude's response text
        """
        if user_input:
            messages = messages + [{"role": "user", "content": user_input}]

        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            system=system_prompt,
            messages=messages
        )

        return response.content[0].text

    def stream_chat(self, system_prompt: str, messages: List[Dict[str, str]], user_input: str = None):
        """
        Stream a message from Claude (for real-time UI updates).
        Yields chunks of text as they arrive.
        """
        if user_input:
            messages = messages + [{"role": "user", "content": user_input}]

        with self.client.messages.stream(
            model=self.model,
            max_tokens=4096,
            system=system_prompt,
            messages=messages
        ) as stream:
            for text in stream.text_stream:
                yield text
