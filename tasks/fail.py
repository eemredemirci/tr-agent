"""Example task that always fails."""

import asyncio

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.5
}

TASK_CONFIG = {
    "name": "failing-task",
    "description": "A task that always fails for testing error handling",
    "prompt": "This task will fail: {text}"
}

async def execute(input_data: dict) -> dict:
    """Execute the task with given input data."""
    # Simulate some processing time
    await asyncio.sleep(0.1)
    
    # Always fail
    return {
        "success": False,
        "error": "This task is designed to fail"
    } 