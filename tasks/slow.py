"""Example task that runs slowly."""

import asyncio

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.5
}

TASK_CONFIG = {
    "name": "slow-task",
    "description": "A task that takes a long time to complete",
    "prompt": "Process this slowly: {text}"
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
        
        # Simulate slow processing
        await asyncio.sleep(5.0)  # Long sleep to simulate slow processing
        result = f"Slow processing of '{input_data['text'][:50]}...': Finally complete..."
        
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