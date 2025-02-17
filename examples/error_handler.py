"""Example error handler task."""

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.3
}

TASK_CONFIG = {
    "name": "error-handler",
    "description": "Handles errors and provides recovery suggestions",
    "prompt": """
    An error occurred in the workflow:
    Error: {input_text}
    
    Please provide:
    1. Error analysis
    2. Recovery steps
    3. Prevention measures
    
    Format the response as a structured error report.
    """
} 