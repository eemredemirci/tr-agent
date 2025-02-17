"""Task executor using Gemini AI."""

import os
from typing import Dict, Any, Optional
from .gemini import GeminiClient
from ..logging import WorkflowLogger

class AITaskExecutor:
    """Executes AI tasks using Gemini."""
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        logger: Optional[WorkflowLogger] = None,
        timeout: int = 30,
        max_retries: int = 3
    ):
        """Initialize task executor."""
        self.client = GeminiClient(
            api_key=api_key,
            timeout=timeout,
            max_retries=max_retries
        )
        self.logger = logger or WorkflowLogger()
        
    async def execute(self, task_type: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute an AI task."""
        self.logger.info(f"Executing {task_type} task")
        self.logger.debug(f"Input data: {input_data}")
        
        try:
            result = await self.client.execute_task(task_type, input_data)
            
            if result["success"]:
                self.logger.info(f"Task {task_type} completed successfully")
                if "generation_time" in result.get("output", {}):
                    self.logger.debug(
                        f"Generation took {result['output']['generation_time']:.2f} seconds"
                    )
                self.logger.debug(f"Output: {result['output']}")
            else:
                self.logger.error(f"Task {task_type} failed: {result['error']}")
                
            return result
            
        except Exception as e:
            error = f"Error executing task {task_type}: {str(e)}"
            self.logger.error(error)
            return {
                "success": False,
                "error": error
            } 