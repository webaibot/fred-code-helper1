from typing import Dict, Any
from .knowledge import code_templates, syntax_references
from .models import SessionState


class BotEngine:
    def __init__(self):
        self.sessions: Dict[str, SessionState] = {}

    def process_message(self, session_id: str, message: str) -> str:
        if session_id not in self.sessions:
            self.sessions[session_id] = SessionState(language='Python')
        session = self.sessions[session_id]

        # Example logic for language detection and response
        if 'python' in message.lower():
            session.language = 'Python'
            return "I see you're interested in Python. Here's a quick syntax reference: " + syntax_references['Python']

        # Provide a code template
        if 'template' in message.lower():
            language = session.language
            return f"Here's a template for {language}: " + code_templates.get(language, "Sorry, I don't have a template for that language yet.")

        # Default response
        return "I'm here to help with your coding needs! What do you want to do today?"

    def reset_session(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]