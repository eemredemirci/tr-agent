"""
İş akışı çalıştırıcı.
Bu modül, tanımlanan görev zincirlerini çalıştırır.
"""

import asyncio
from typing import Dict, Any, List, Optional, Set, Type
from concurrent.futures import ThreadPoolExecutor
import json
import os
import time
import psutil
from dataclasses import dataclass

from task_chain import TaskChain, TaskNode, TaskType, TaskPriority, ResourceRequirements

@dataclass
class SystemResources:
    available_memory_mb: int
    available_cpu_cores: float
    
class ChainExecutorBase:
    """Base class for chain executors"""
    async def execute(self, chain: TaskChain, context: Dict[str, Any], verbose: bool) -> Dict[str, Any]:
        raise NotImplementedError

class SequentialExecutor(ChainExecutorBase):
    async def execute(self, chain: TaskChain, context: Dict[str, Any], verbose: bool) -> Dict[str, Any]:
        result = {"success": True, "nodes": []}
        try:
            for node in chain.nodes:
                if verbose:
                    print(f"\nExecuting node: {node.name}")
                    
                if isinstance(node, TaskChain):
                    node_result = await WorkflowExecutor.execute_chain(node, context, verbose)
                else:
                    node_result = await WorkflowExecutor.execute_node(node, context, verbose)
                    
                if not node_result.get("success", False):
                    if verbose:
                        print(f"Node failed: {node.name} - {node_result.get('error', 'Unknown error')}")
                    return node_result
                    
                result["nodes"].append({
                    "name": node.name,
                    "result": node_result
                })
                
                if verbose:
                    print(f"Node completed: {node.name}")
                    print(f"Current context: {context}")
                    
            result["success"] = True
            result["context"] = context
            return result
            
        except Exception as e:
            error_msg = f"Sequential execution failed: {str(e)}"
            if verbose:
                print(f"Error: {error_msg}")
            return {
                "success": False,
                "error": error_msg
            }

class ParallelExecutor(ChainExecutorBase):
    async def execute(self, chain: TaskChain, context: Dict[str, Any], verbose: bool) -> Dict[str, Any]:
        tasks = []
        for node in chain.nodes:
            if isinstance(node, TaskChain):
                tasks.append(WorkflowExecutor.execute_chain(node, context, verbose))
            else:
                tasks.append(WorkflowExecutor.execute_node(node, context, verbose))
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return {"success": True, "results": results}

class ConditionalExecutor(ChainExecutorBase):
    async def execute(self, chain: TaskChain, context: Dict[str, Any], verbose: bool) -> Dict[str, Any]:
        result = {"success": True, "nodes": []}
        for node in chain.nodes:
            if node.condition and not eval(node.condition, {}, context):
                continue
            if isinstance(node, TaskChain):
                node_result = await WorkflowExecutor.execute_chain(node, context, verbose)
            else:
                node_result = await WorkflowExecutor.execute_node(node, context, verbose)
            if not node_result["success"]:
                return node_result
            result["nodes"].append({"name": node.name, "result": node_result})
        return result

class LoopExecutor(ChainExecutorBase):
    async def execute(self, chain: TaskChain, context: Dict[str, Any], verbose: bool) -> Dict[str, Any]:
        result = {"success": True, "iterations": []}
        iteration = 0
        while True:
            if chain.max_iterations and iteration >= chain.max_iterations:
                break
            if chain.condition and not eval(chain.condition, {}, context):
                break
            iteration_result = {"success": True, "nodes": []}
            for node in chain.nodes:
                if isinstance(node, TaskChain):
                    node_result = await WorkflowExecutor.execute_chain(node, context, verbose)
                else:
                    node_result = await WorkflowExecutor.execute_node(node, context, verbose)
                if not node_result["success"]:
                    return node_result
                iteration_result["nodes"].append({"name": node.name, "result": node_result})
            result["iterations"].append(iteration_result)
            iteration += 1
            context["counter"] = iteration
        return result

class ChainExecutorRegistry:
    """Registry for chain type executors"""
    _executors: Dict[str, Type[ChainExecutorBase]] = {}
    
    @classmethod
    def register_default_executors(cls):
        """Register default chain type executors."""
        if not cls._executors:
            cls._executors.update({
                TaskType.SEQUENTIAL.value: SequentialExecutor,
                TaskType.PARALLEL.value: ParallelExecutor,
                TaskType.CONDITIONAL.value: ConditionalExecutor,
                TaskType.LOOP.value: LoopExecutor
            })

    @classmethod
    def get_executor(cls, chain_type: TaskType) -> Optional[ChainExecutorBase]:
        """Get an executor instance for the given chain type."""
        cls.register_default_executors()
        executor_class = cls._executors.get(chain_type.value)
        if executor_class:
            return executor_class()
        return None

    @classmethod
    def register_executor(cls, chain_type: TaskType, executor_class: Type[ChainExecutorBase]):
        """Register a new executor class for a chain type."""
        cls._executors[chain_type.value] = executor_class

class WorkflowExecutor:
    def __init__(self, task_executor=None, logger=None):
        """Initialize the workflow executor."""
        self.context: Dict[str, Any] = {}
        self.task_executor = task_executor
        self.logger = logger
        self._setup_resources()
        ChainExecutorRegistry.register_default_executors()
        
    def _setup_resources(self) -> None:
        """Set up system resource monitoring."""
        self.system_resources = SystemResources(
            available_memory_mb=psutil.virtual_memory().available // (1024 * 1024),
            available_cpu_cores=psutil.cpu_count(logical=True)
        )
        
    def _check_resources(self, requirements: ResourceRequirements) -> bool:
        """Check if required resources are available."""
        return (
            requirements.memory_mb <= self.system_resources.available_memory_mb and
            requirements.cpu_cores <= self.system_resources.available_cpu_cores
        )
        
    async def execute_workflow(self, chain: TaskChain, input_data: Dict[str, Any], verbose: bool = False) -> Dict[str, Any]:
        """Execute a workflow chain with the given input data."""
        try:
            # Initialize context with input data
            self.context.clear()
            self.context.update(input_data)
            
            if verbose:
                print(f"\nExecuting workflow: {chain.name}")
                print(f"Type: {chain.type}")
                print(f"Input data: {input_data}")
                print(f"Initial context: {self.context}")
                
            # Check resource requirements for all nodes
            for node in chain.nodes:
                if node.resources and not self._check_resources(node.resources):
                    error_msg = f"Insufficient resources for task: {node.name}"
                    if verbose:
                        print(f"Error: {error_msg}")
                        print(f"Required: {node.resources}")
                        print(f"Available: {self.system_resources}")
                    return {
                        "success": False,
                        "error": error_msg
                    }
                    
            # Execute with timeout if specified
            if chain.timeout_seconds:
                if verbose:
                    print(f"Executing with timeout: {chain.timeout_seconds} seconds")
                try:
                    result = await asyncio.wait_for(
                        self.execute_chain(chain, self.context, verbose),
                        timeout=chain.timeout_seconds
                    )
                except asyncio.TimeoutError:
                    error_msg = f"Workflow timeout after {chain.timeout_seconds} seconds"
                    if verbose:
                        print(f"Error: {error_msg}")
                    return {
                        "success": False,
                        "error": error_msg
                    }
            else:
                if verbose:
                    print("Executing without timeout")
                result = await self.execute_chain(chain, self.context, verbose)

            if verbose:
                print(f"Workflow result: {result}")
                print(f"Final context: {self.context}")

            # Include context in the result
            if isinstance(result, dict):
                result["context"] = self.context.copy()
            return result
            
        except Exception as e:
            error_msg = f"Workflow execution failed: {str(e)}"
            if verbose:
                print(f"Error: {error_msg}")
                import traceback
                print(f"Traceback: {traceback.format_exc()}")
            if chain.error_handler:
                return await self._handle_error(chain.error_handler, str(e), verbose)
            return {
                "success": False,
                "error": error_msg,
                "exception": str(e)
            }
            
    @staticmethod
    async def execute_chain(chain: TaskChain, context: Dict[str, Any], verbose: bool) -> Dict[str, Any]:
        """Execute a chain using the appropriate executor"""
        try:
            if verbose:
                print(f"\nExecuting chain: {chain.name}")
                print(f"Chain type: {chain.type}")
                print(f"Context before execution: {context}")
                
            # Get the appropriate executor for the chain type
            executor = ChainExecutorRegistry.get_executor(chain.type)
            if not executor:
                error_msg = f"Unsupported chain type: {chain.type}"
                if verbose:
                    print(f"Error: {error_msg}")
                return {
                    "success": False,
                    "error": error_msg
                }
                
            if verbose:
                print(f"Using executor: {executor.__class__.__name__}")
                
            # Execute the chain
            result = await executor.execute(chain, context, verbose)
            
            # Handle execution result
            if not isinstance(result, dict):
                if verbose:
                    print(f"Converting non-dict result to dict: {result}")
                result = {"success": True, "output": result}
            if "success" not in result:
                result["success"] = True
                
            if verbose:
                print(f"Chain result: {result}")
                print(f"Context after execution: {context}")
                
            return result
            
        except Exception as e:
            error_msg = f"Chain execution failed: {str(e)}"
            if verbose:
                print(f"Error: {error_msg}")
                import traceback
                print(f"Traceback: {traceback.format_exc()}")
            return {
                "success": False,
                "error": error_msg,
                "exception": str(e)
            }

    @staticmethod
    async def execute_node(node: TaskNode, context: Dict[str, Any], verbose: bool) -> Dict[str, Any]:
        """Execute a single task node"""
        try:
            if verbose:
                print(f"\nExecuting node: {node.name}")
                print(f"Task file: {node.task_file}")
                print(f"Context before execution: {context}")
                
            # Prepare input data
            input_data = {}
            for key, value in node.input_mapping.items():
                if isinstance(value, str) and value.startswith("{") and value.endswith("}"):
                    context_key = value[1:-1]
                    if context_key not in context:
                        error_msg = f"Missing context key: {context_key}"
                        if verbose:
                            print(f"Error: {error_msg}")
                        raise ValueError(error_msg)
                    input_data[key] = context[context_key]
                else:
                    input_data[key] = value
                    
            if verbose:
                print(f"Prepared input data: {input_data}")
                
            # Load and execute task
            task_file = os.path.abspath(node.task_file)
            if not os.path.exists(task_file):
                # Try relative to the project root
                project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                task_file = os.path.join(project_root, node.task_file)
                if not os.path.exists(task_file):
                    error_msg = f"Task file not found: {node.task_file}"
                    if verbose:
                        print(f"Error: {error_msg}")
                        print(f"Tried paths:")
                        print(f"  - {os.path.abspath(node.task_file)}")
                        print(f"  - {task_file}")
                    raise FileNotFoundError(error_msg)
                    
            if verbose:
                print(f"Loading task from: {task_file}")
                
            task_module = WorkflowExecutor._load_task_module(task_file)
            if not hasattr(task_module, "execute"):
                error_msg = f"Task module {task_file} must have an execute function"
                if verbose:
                    print(f"Error: {error_msg}")
                raise ValueError(error_msg)
                
            if verbose:
                print("Executing task...")
                
            result = await task_module.execute(input_data)
            
            # Ensure result is a dictionary with required fields
            if not isinstance(result, dict):
                if verbose:
                    print(f"Converting non-dict result to dict: {result}")
                result = {"success": True, "output": result}
            elif "success" not in result:
                result["success"] = True
                
            # Update context with output mappings
            if result.get("success", False):
                output_data = result.get("output", {})
                if verbose:
                    print(f"Task output data: {output_data}")
                    print(f"Output mapping: {node.output_mapping}")
                for key, value in node.output_mapping.items():
                    if isinstance(value, str) and value.startswith("{") and value.endswith("}"):
                        context_key = value[1:-1]
                        if key in output_data:
                            context[context_key] = output_data[key]
                            if verbose:
                                print(f"Updated context: {context_key} = {output_data[key]}")
                        else:
                            if verbose:
                                print(f"Warning: Output key '{key}' not found in task output data")
                                print(f"Available keys in output: {list(output_data.keys())}")
                                print(f"Current context: {context}")
                    else:
                        context[value] = output_data.get(key)
                        if verbose:
                            print(f"Updated context (direct): {value} = {output_data.get(key)}")
                            
            if verbose:
                print(f"Task result: {result}")
                print(f"Context after execution: {context}")
                
            return result
            
        except Exception as e:
            error_msg = f"Node execution failed: {str(e)}"
            if verbose:
                print(f"Error: {error_msg}")
                import traceback
                print(f"Traceback: {traceback.format_exc()}")
            return {
                "success": False,
                "error": error_msg,
                "exception": str(e)
            }

    @staticmethod
    def _load_task_module(task_file: str) -> Any:
        """Load a task module from file."""
        import importlib.util
        
        if not os.path.isabs(task_file):
            task_file = os.path.abspath(task_file)
            
        spec = importlib.util.spec_from_file_location("task_module", task_file)
        if spec is None or spec.loader is None:
            raise ImportError(f"Could not load task file: {task_file}")
            
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
        
    def _prepare_input(self, mapping: Dict[str, str]) -> Dict[str, Any]:
        """Prepare input text by replacing variables with context values."""
        result = {}
        for key, value in mapping.items():
            if isinstance(value, str) and value.startswith("{") and value.endswith("}"):
                var_name = value[1:-1]
                if var_name in self.context:
                    result[key] = self.context[var_name]
                else:
                    result[key] = value
            else:
                result[key] = value
        return result
        
    def _map_output(self, mapping: Dict[str, str], output: Dict[str, Any]) -> Dict[str, Any]:
        """Map task output to context variables."""
        result = {}
        for key, value in mapping.items():
            if key in output:
                result[value] = output[key]
        return result

    def _release_resources(self) -> None:
        """Release acquired resources back to the system pool."""
        # Update system resource availability
        self._setup_resources()  # Re-check available resources

    @staticmethod
    def normalize_chain_type(chain_type) -> TaskType:
        """Convert string chain type to TaskType enum"""
        if isinstance(chain_type, TaskType):
            return chain_type
        if isinstance(chain_type, str):
            try:
                return TaskType(chain_type.lower())
            except ValueError:
                try:
                    return TaskType[chain_type.upper()]
                except KeyError:
                    raise ValueError(f"Invalid chain type: {chain_type}")
        raise ValueError(f"Invalid chain type: {chain_type}")

    async def _handle_error(self, error_handler: str, error_msg: str, verbose: bool) -> Dict[str, Any]:
        """Handle error by executing error handler task."""
        try:
            if verbose:
                print(f"Executing error handler: {error_handler}")
                
            error_node = TaskNode(
                name="error_handler",
                task_file=error_handler,
                input_mapping={"error": error_msg},
                output_mapping={}
            )
            
            result = await self.execute_node(error_node, self.context, verbose)
            if not result["success"]:
                return {
                    "success": False,
                    "error": f"Error handler failed: {result.get('error', 'Unknown error')}"
                }
                
            return {
                "success": True,
                "error_handled": True,
                "original_error": error_msg,
                "handler_result": result
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Error handler failed: {str(e)}"
            }

# Örnek kullanım
if __name__ == "__main__":
    from task_chain import WorkflowEngine
    
    # İş akışı motoru ve ajanı oluştur
    engine = WorkflowEngine()
    executor = WorkflowExecutor()
    
    # Örnek bir iş akışı yükle
    workflow = engine.get_workflow("code-quality-pipeline")
    
    # İş akışını çalıştır
    input_data = {
        "input": """
def example(a, b):
    if a > b:
        return a
    return b
"""
    }
    
    asyncio.run(executor.execute_workflow(workflow, input_data, verbose=True)) 