"""Example task that simulates long-running operations."""

import time

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.3
}

TASK_CONFIG = {
    "name": "slow-processor",
    "description": "Simulates a long-running task for timeout testing",
    "prompt": """
    This is a slow task that will take time to complete.
    Input: {input_text}
    
    [Simulating long processing time...]
    """
}

# Simulate slow processing
time.sleep(5)  # Sleep for 5 seconds to trigger timeout 