"""Example error handler task."""

import asyncio

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.5
}

TASK_CONFIG = {
    "name": "error-handler",
    "description": "Handles errors from failed tasks",
    "prompt": "Handle the following error: {error}"
}

async def execute(input_data: dict) -> dict:
    """Execute the task with given input data."""
    try:
        # Validate input
        if "error" not in input_data:
            return {
                "success": False,
                "error": "Missing required input: error"
            }
            
        # Format prompt
        prompt = TASK_CONFIG["prompt"].format(error=input_data["error"])
        
        # Simulate error handling
        await asyncio.sleep(0.1)  # Simulate processing time
        result = f"Error handled: {input_data['error'][:50]}..."
        
        return {
            "success": True,
            "output": {
                "result": result,
                "error_handled": True
            }
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Error handler failed: {str(e)}"
        } 