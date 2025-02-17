"""Example task that simulates errors for testing."""

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.3
}

TASK_CONFIG = {
    "name": "error-simulator",
    "description": "Simulates various error conditions for testing",
    "prompt": """
    This task will simulate an error condition.
    Input: {input_text}
    
    Error types:
    1. Timeout
    2. API error
    3. Invalid input
    4. Resource exhaustion
    
    [Intentionally raising an error for testing purposes]
    """
} 