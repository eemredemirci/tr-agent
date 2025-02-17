"""
Görev zinciri sistemi.
Bu modül, AI görevlerinin birbirine bağlanarak karmaşık iş akışları oluşturmasını sağlar.
"""

from typing import Dict, Any, List, Optional, Union, Callable
from dataclasses import dataclass, field
from enum import Enum
import json
import os

class TaskType(Enum):
    """Task types for workflow execution."""
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    CONDITIONAL = "conditional"
    LOOP = "loop"

class TaskPriority(Enum):
    """Task priority levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class ResourceRequirements:
    """Resource requirements for a task."""
    memory_mb: int = 0
    cpu_cores: float = 0.0
    timeout_seconds: Optional[int] = None
    max_tokens: Optional[int] = None  # For AI tasks
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ResourceRequirements':
        """Create ResourceRequirements from dictionary."""
        return cls(
            memory_mb=data.get("memory_mb", 0),
            cpu_cores=data.get("cpu_cores", 0.0),
            timeout_seconds=data.get("timeout_seconds"),
            max_tokens=data.get("max_tokens")
        )

@dataclass
class TaskNode:
    """Task node in a workflow chain."""
    name: str
    task_file: str
    input_mapping: Dict[str, str] = field(default_factory=dict)
    output_mapping: Dict[str, str] = field(default_factory=dict)
    description: Optional[str] = None
    priority: TaskPriority = TaskPriority.MEDIUM
    resources: Optional[ResourceRequirements] = None
    retry_count: int = 0
    retry_delay_seconds: Optional[int] = None
    error_handler: Optional[str] = None
    condition: Optional[str] = None

@dataclass
class TaskChain:
    """Task chain for workflow execution."""
    name: str
    type: TaskType
    description: str = ""
    nodes: List[Union[TaskNode, 'TaskChain']] = field(default_factory=list)
    max_parallel_tasks: Optional[int] = None
    error_handler: Optional[str] = None
    timeout_seconds: Optional[int] = None
    condition: Optional[str] = None
    max_iterations: Optional[int] = None
    
    def __post_init__(self):
        """Validate and convert fields after initialization."""
        # Handle string input
        if isinstance(self.type, str):
            try:
                # Try to convert string to TaskType
                self.type = TaskType(self.type.lower())
            except ValueError:
                try:
                    # Try to get enum by name
                    self.type = TaskType[self.type.upper()]
                except KeyError:
                    raise ValueError(f"Invalid task type: {self.type}")
        # Handle enum input
        elif isinstance(self.type, TaskType):
            pass
        else:
            raise ValueError(f"Invalid task type: {self.type}")
            
        # Validate nodes
        if not self.nodes:
            raise ValueError("Chain must have at least one node")
            
        # Validate max_parallel_tasks
        if self.type == TaskType.PARALLEL and self.max_parallel_tasks is not None:
            if not isinstance(self.max_parallel_tasks, int) or self.max_parallel_tasks < 1:
                raise ValueError("max_parallel_tasks must be a positive integer")
                
        # Validate condition and max_iterations for loop type
        if self.type == TaskType.LOOP:
            if not self.condition and not self.max_iterations:
                raise ValueError("Loop chain must have either condition or max_iterations")

class WorkflowEngine:
    def __init__(self, storage_dir: str = "~/.tr-agent/workflows"):
        self.storage_dir = os.path.expanduser(storage_dir)
        self.workflows: Dict[str, TaskChain] = {}
        self._load_workflows()
        
    def register_workflow(self, workflow: Dict[str, Any]) -> TaskChain:
        """Register a new workflow."""
        if "type" not in workflow:
            raise ValueError("Workflow must have a type")
            
        try:
            TaskType(workflow["type"])
        except ValueError:
            raise ValueError(f"Invalid workflow type: {workflow['type']}")
            
        chain = self._create_chain(workflow)
        self.workflows[chain.name] = chain
        self._save_workflows()
        return chain
        
    def get_workflow(self, name: str) -> TaskChain:
        """Get a registered workflow."""
        if name not in self.workflows:
            raise KeyError(f"Workflow '{name}' not found")
        return self.workflows[name]
        
    def list_workflows(self) -> List[TaskChain]:
        """List all registered workflows."""
        return list(self.workflows.values())
        
    def _create_chain(self, data: Dict[str, Any]) -> TaskChain:
        """Create a task chain from dictionary data."""
        nodes = []
        for node_data in data.get("nodes", []):
            if "type" in node_data:
                # This is a nested chain
                nodes.append(self._create_chain(node_data))
            else:
                # This is a task node
                nodes.append(self._create_node(node_data))
                
        return TaskChain(
            name=data["name"],
            type=data["type"],
            description=data.get("description", ""),
            nodes=nodes,
            max_parallel_tasks=data.get("max_parallel_tasks"),
            error_handler=data.get("error_handler"),
            timeout_seconds=data.get("timeout_seconds"),
            condition=data.get("condition"),
            max_iterations=data.get("max_iterations")
        )
        
    def _create_node(self, data: Dict[str, Any]) -> TaskNode:
        """Create a task node from dictionary data."""
        resources = None
        if "resources" in data:
            resources = ResourceRequirements.from_dict(data["resources"])
            
        return TaskNode(
            name=data["name"],
            task_file=data["task_file"],
            input_mapping=data.get("input_mapping", {}),
            output_mapping=data.get("output_mapping", {}),
            description=data.get("description"),
            priority=TaskPriority(data.get("priority", "medium")),
            resources=resources,
            retry_count=data.get("retry_count", 0),
            retry_delay_seconds=data.get("retry_delay_seconds"),
            error_handler=data.get("error_handler"),
            condition=data.get("condition")
        )
        
    def _load_workflows(self) -> None:
        """Load workflows from storage."""
        if not os.path.exists(self.storage_dir):
            os.makedirs(self.storage_dir)
            return
            
        for filename in os.listdir(self.storage_dir):
            if filename.endswith(".json"):
                with open(os.path.join(self.storage_dir, filename), "r") as f:
                    workflow = json.load(f)
                    chain = self._create_chain(workflow)
                    self.workflows[chain.name] = chain
                    
    def _save_workflows(self) -> None:
        """Save workflows to storage."""
        if not os.path.exists(self.storage_dir):
            os.makedirs(self.storage_dir)
            
        for name, chain in self.workflows.items():
            filename = f"{name}.json"
            with open(os.path.join(self.storage_dir, filename), "w") as f:
                json.dump(self._serialize_chain(chain), f, indent=2)
                
    def _serialize_chain(self, chain: TaskChain) -> Dict[str, Any]:
        """Serialize a task chain to dictionary."""
        nodes = []
        for node in chain.nodes:
            if isinstance(node, TaskChain):
                nodes.append(self._serialize_chain(node))
            else:
                nodes.append(self._serialize_node(node))
                
        return {
            "name": chain.name,
            "type": chain.type.value,
            "description": chain.description,
            "nodes": nodes,
            "max_parallel_tasks": chain.max_parallel_tasks,
            "error_handler": chain.error_handler,
            "timeout_seconds": chain.timeout_seconds,
            "condition": chain.condition,
            "max_iterations": chain.max_iterations
        }
        
    def _serialize_node(self, node: TaskNode) -> Dict[str, Any]:
        """Serialize a task node to dictionary."""
        data = {
            "name": node.name,
            "task_file": node.task_file,
            "input_mapping": node.input_mapping,
            "output_mapping": node.output_mapping,
            "description": node.description,
            "priority": node.priority.value,
            "retry_count": node.retry_count,
            "retry_delay_seconds": node.retry_delay_seconds,
            "error_handler": node.error_handler,
            "condition": node.condition
        }
        
        if node.resources:
            data["resources"] = {
                "memory_mb": node.resources.memory_mb,
                "cpu_cores": node.resources.cpu_cores,
                "timeout_seconds": node.resources.timeout_seconds,
                "max_tokens": node.resources.max_tokens
            }
            
        return data

# Örnek kullanım
if __name__ == "__main__":
    # İş akışı motoru oluştur
    engine = WorkflowEngine()
    
    # Örnek bir iş akışı tanımla
    workflow = {
        "name": "code-quality-pipeline",
        "description": "Kod kalite kontrol ve iyileştirme zinciri",
        "type": "sequential",
        "nodes": [
            {
                "name": "analyze",
                "task_file": "examples/code_review.py",
                "input_mapping": {
                    "code": "{input}"
                },
                "output_mapping": {
                    "metrics": "analysis_result"
                }
            },
            {
                "name": "improve",
                "task_file": "examples/code_improver.py",
                "input_mapping": {
                    "code": "{input}",
                    "metrics": "{analysis_result}"
                },
                "output_mapping": {
                    "improved_code": "result"
                }
            }
        ]
    }
    
    # İş akışını kaydet
    chain = engine.register_workflow(workflow)
    print(f"'{chain.name}' iş akışı kaydedildi")
    
    # Kayıtlı iş akışlarını listele
    workflows = engine.list_workflows()
    for wf in workflows:
        print(f"\n- {wf.name}")
        print(f"  {wf.description}")
        print(f"  Tip: {wf.type.value}")
        print(f"  Düğüm sayısı: {len(wf.nodes)}")
        print(f"  Paralel görev sayısı: {wf.max_parallel_tasks}")
        print(f"  Zaman aşımı: {wf.timeout_seconds} saniye") 