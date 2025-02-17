"""Example task that processes text input."""

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.3
}

TASK_CONFIG = {
    "name": "text-processor",
    "description": "Processes input text and returns analysis",
    "prompt": """
    Analyze this text and provide insights:
    Text: {input_text}
    
    Please consider:
    1. Key points
    2. Sentiment
    3. Main themes
    """
} 