"""Gemini AI client for task execution."""

import os
import google.generativeai as genai
from typing import Dict, Any, Optional
import logging
import absl.logging
import time
import asyncio
from concurrent.futures import ThreadPoolExecutor

# Disable absl logging warnings
logging.root.removeHandler(absl.logging._absl_handler)
absl.logging._warn_preinit_stderr = False

class GeminiClient:
    """Client for interacting with Google's Gemini AI."""
    
    def __init__(self, api_key: Optional[str] = None, timeout: int = 30, max_retries: int = 3):
        """Initialize Gemini client."""
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("Gemini API key is required")
            
        self.timeout = timeout
        self.max_retries = max_retries
        self.executor = ThreadPoolExecutor(max_workers=4)
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Get default model
        self.model = genai.GenerativeModel('gemini-pro')
        
    async def generate(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """Generate text using Gemini with retry logic."""
        retries = 0
        last_error = None
        
        while retries < self.max_retries:
            try:
                start_time = time.time()
                
                # Generate response with timeout
                response = await self._generate_with_timeout(prompt, **kwargs)
                
                return {
                    "success": True,
                    "output": {
                        "text": response.text,
                        "model": "gemini-pro",
                        "generation_time": time.time() - start_time
                    }
                }
                
            except TimeoutError as e:
                last_error = f"Timeout after {self.timeout} seconds"
            except Exception as e:
                last_error = str(e)
                
            retries += 1
            if retries < self.max_retries:
                # Wait before retrying (exponential backoff)
                await asyncio.sleep(2 ** retries)
                
        return {
            "success": False,
            "error": f"Failed after {retries} retries. Last error: {last_error}"
        }
        
    async def _generate_with_timeout(self, prompt: str, **kwargs) -> Any:
        """Generate response with timeout."""
        try:
            # Run generate_content in a thread pool
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                self.executor,
                lambda: self.model.generate_content(prompt, **kwargs)
            )
            
            if not response:
                raise ValueError("Empty response from Gemini")
                
            return response
            
        except Exception as e:
            raise e
            
    async def analyze(self, text: str) -> Dict[str, Any]:
        """Analyze text and provide insights."""
        prompt = f"""Analyze the following text and provide key insights:

Text: {text}

Please provide:
1. Main topics and themes
2. Key points and arguments
3. Potential implications
4. Areas for further exploration

Format your response in a clear, structured way."""
        
        return await self.generate(prompt)
        
    async def generate_insights(self, analysis: str) -> Dict[str, Any]:
        """Generate actionable insights from analysis."""
        prompt = f"""Based on the following analysis, generate actionable insights and recommendations:

Analysis: {analysis}

Please provide:
1. Key findings
2. Actionable recommendations
3. Priority levels for each recommendation
4. Implementation timeline
5. Expected outcomes

Format your response in a structured way with clear sections."""
        
        return await self.generate(prompt)
        
    async def execute_task(self, task_type: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute an AI task."""
        handlers = {
            "analyze": self.analyze,
            "generate-insights": self.generate_insights
        }
        
        handler = handlers.get(task_type)
        if not handler:
            return {
                "success": False,
                "error": f"Unsupported task type: {task_type}"
            }
            
        if "text" not in input_data:
            return {
                "success": False,
                "error": "Missing required input: text"
            }
            
        return await handler(input_data["text"]) 