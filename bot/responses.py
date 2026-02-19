def greeting_message():
    return "Hello! I'm Fred, your coding assistant. How can I help you today?"

def error_message():
    return "Oops! Something went wrong. Could you please try again?"

def help_text():
    return "I can provide code templates, syntax references, and help with common algorithms. Just ask!"

def dynamic_response(message: str) -> str:
    if 'hello' in message.lower():
        return greeting_message()
    return "I'm here to assist you with coding!"