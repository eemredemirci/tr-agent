"""Example task that requires heavy resources."""

import asyncio

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.5
}

TASK_CONFIG = {
    "name": "resource-heavy-task",
    "description": "A task that requires significant system resources",
    "prompt": "Process this with heavy resources: {text}"
}

async def execute(input_data: dict) -> dict:
    """Execute the task with given input data."""
    try:
        # Validate input
        if "text" not in input_data:
            return {
                "success": False,
                "error": "Missing required input: text"
            }
            
        # Format prompt
        prompt = TASK_CONFIG["prompt"].format(text=input_data["text"])
        
        # Simulate heavy processing
        await asyncio.sleep(0.5)  # Longer sleep to simulate heavy processing
        result = f"Heavy processing of '{input_data['text'][:50]}...': Resource intensive result..."
        
        return {
            "success": True,
            "output": {
                "result": result
            }
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        } 