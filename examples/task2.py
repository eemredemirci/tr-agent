"""Example task that processes analysis results."""

AI_CONFIG = {
    "provider": "gemini",
    "model": "gemini-pro",
    "temperature": 0.5
}

TASK_CONFIG = {
    "name": "insight-summarizer",
    "description": "Summarizes analysis results into actionable insights",
    "prompt": """
    Based on this analysis, provide actionable recommendations:
    Analysis: {input_text}
    
    Please provide:
    1. Key takeaways
    2. Recommended actions
    3. Priority levels
    """
} 