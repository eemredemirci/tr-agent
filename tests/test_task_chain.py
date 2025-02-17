"""Test suite for task chain functionality."""

import pytest
import os
import json
from src.task_chain import (
    TaskType,
    TaskPriority,
    ResourceRequirements,
    TaskNode,
    TaskChain,
    WorkflowEngine
)

@pytest.fixture
def workflow_engine():
    """Create a temporary workflow engine for testing."""
    test_dir = "test_workflows"
    engine = WorkflowEngine(storage_dir=test_dir)
    yield engine
    # Cleanup
    if os.path.exists(test_dir):
        for file in os.listdir(test_dir):
            os.remove(os.path.join(test_dir, file))
        os.rmdir(test_dir)

@pytest.fixture
def sample_workflow():
    """Create a sample workflow configuration."""
    return {
        "name": "test-workflow",
        "description": "Test workflow",
        "type": "sequential",
        "nodes": [
            {
                "name": "task1",
                "task_file": "examples/task1.py",
                "input_mapping": {"text": "{input}"},
                "output_mapping": {"result": "task1_output"},
                "priority": "medium",
                "resources": {
                    "memory_mb": 1024,
                    "cpu_cores": 1.0,
                    "max_tokens": 1000,
                    "timeout_seconds": 30
                }
            },
            {
                "name": "task2",
                "task_file": "examples/task2.py",
                "input_mapping": {"data": "{task1_output}"},
                "output_mapping": {"result": "final_output"},
                "condition": "{task1_output}.success == True"
            }
        ]
    }

def test_create_task_node():
    """Test TaskNode creation with various configurations."""
    node = TaskNode(
        name="test-task",
        task_file="test.py",
        input_mapping={"input": "value"},
        output_mapping={"output": "result"},
        priority=TaskPriority.HIGH,
        resources=ResourceRequirements(
            memory_mb=1024,
            cpu_cores=1.0
        )
    )
    
    assert node.name == "test-task"
    assert node.task_file == "test.py"
    assert node.priority == TaskPriority.HIGH
    assert node.resources.memory_mb == 1024
    assert node.resources.cpu_cores == 1.0

def test_create_task_chain():
    """Test TaskChain creation with nested nodes."""
    nodes = [
        TaskNode(
            name="node1",
            task_file="test1.py"
        ),
        TaskNode(
            name="node2",
            task_file="test2.py"
        )
    ]
    
    chain = TaskChain(
        name="test-chain",
        description="Test chain",
        type=TaskType.SEQUENTIAL,
        nodes=nodes,
        max_parallel_tasks=2
    )
    
    assert chain.name == "test-chain"
    assert chain.type == TaskType.SEQUENTIAL
    assert len(chain.nodes) == 2
    assert chain.max_parallel_tasks == 2

def test_workflow_registration(workflow_engine, sample_workflow):
    """Test workflow registration and retrieval."""
    chain = workflow_engine.register_workflow(sample_workflow)
    
    assert chain.name == "test-workflow"
    assert chain.type == TaskType.SEQUENTIAL
    assert len(chain.nodes) == 2
    
    # Test retrieval
    retrieved = workflow_engine.get_workflow("test-workflow")
    assert retrieved.name == chain.name
    assert len(retrieved.nodes) == len(chain.nodes)

def test_workflow_listing(workflow_engine, sample_workflow):
    """Test workflow listing functionality."""
    workflow_engine.register_workflow(sample_workflow)
    workflows = workflow_engine.list_workflows()
    
    assert len(workflows) == 1
    assert workflows[0].name == "test-workflow"
    assert workflows[0].type == TaskType.SEQUENTIAL
    assert len(workflows[0].nodes) == 2

def test_workflow_persistence(workflow_engine, sample_workflow):
    """Test workflow saving and loading from disk."""
    chain = workflow_engine.register_workflow(sample_workflow)
    
    # Create new engine instance to test loading
    new_engine = WorkflowEngine(storage_dir=workflow_engine.storage_dir)
    loaded_chain = new_engine.get_workflow(chain.name)
    
    assert loaded_chain.name == chain.name
    assert loaded_chain.description == chain.description
    assert len(loaded_chain.nodes) == len(chain.nodes)

def test_invalid_workflow(workflow_engine):
    """Test handling of invalid workflow configurations."""
    with pytest.raises(ValueError):
        workflow_engine.register_workflow({
            "name": "invalid",
            "description": "Invalid workflow"
            # Missing type field
        })

def test_resource_requirements():
    """Test resource requirements validation."""
    resources = ResourceRequirements(
        memory_mb=1024,
        cpu_cores=2.0,
        max_tokens=1000,
        timeout_seconds=30
    )
    
    assert resources.memory_mb == 1024
    assert resources.cpu_cores == 2.0
    assert resources.max_tokens == 1000
    assert resources.timeout_seconds == 30

def test_task_priorities():
    """Test task priority handling."""
    node1 = TaskNode(
        name="high-priority",
        task_file="test.py",
        priority=TaskPriority.HIGH
    )
    
    node2 = TaskNode(
        name="low-priority",
        task_file="test.py",
        priority=TaskPriority.LOW
    )
    
    assert node1.priority.value == "high"
    assert node2.priority.value == "low"

def test_nested_workflows(workflow_engine):
    """Test nested workflow configurations."""
    nested_workflow = {
        "name": "nested-workflow",
        "description": "Workflow with nested chains",
        "type": "sequential",
        "nodes": [
            {
                "name": "subchain",
                "description": "Nested chain",
                "type": "parallel",
                "nodes": [
                    {
                        "name": "subtask1",
                        "task_file": "test1.py"
                    },
                    {
                        "name": "subtask2",
                        "task_file": "test2.py"
                    }
                ]
            }
        ]
    }
    
    chain = workflow_engine.register_workflow(nested_workflow)
    assert isinstance(chain.nodes[0], TaskChain)
    assert chain.nodes[0].type == TaskType.PARALLEL
    assert len(chain.nodes[0].nodes) == 2

def test_task_node_creation():
    """Test creating a task node with various configurations."""
    # Basic task node
    node = TaskNode(
        name="test_task",
        task_file="tasks/test.py"
    )
    assert node.name == "test_task"
    assert node.task_file == "tasks/test.py"
    assert node.priority == TaskPriority.MEDIUM
    assert node.retry_count == 0
    
    # Task node with custom settings
    node = TaskNode(
        name="custom_task",
        task_file="tasks/custom.py",
        input_mapping={"text": "{input}"},
        output_mapping={"result": "output"},
        resources=ResourceRequirements(memory_mb=1024, cpu_cores=2.0),
        priority=TaskPriority.HIGH,
        retry_count=3,
        retry_delay_seconds=5,
        condition="success == True",
        error_handler="tasks/error.py"
    )
    assert node.name == "custom_task"
    assert node.priority == TaskPriority.HIGH
    assert node.retry_count == 3
    assert node.retry_delay_seconds == 5
    assert node.condition == "success == True"
    assert node.error_handler == "tasks/error.py"
    assert node.resources.memory_mb == 1024
    assert node.resources.cpu_cores == 2.0

def test_task_chain_creation():
    """Test creating task chains with different types and configurations."""
    # Sequential chain
    chain = TaskChain(
        name="sequential_chain",
        description="Sequential chain",
        type=TaskType.SEQUENTIAL,
        nodes=[
            TaskNode(name="task1", task_file="tasks/t1.py"),
            TaskNode(name="task2", task_file="tasks/t2.py")
        ]
    )
    assert chain.name == "sequential_chain"
    assert chain.type == TaskType.SEQUENTIAL
    assert len(chain.nodes) == 2
    
    # Parallel chain with limits
    chain = TaskChain(
        name="parallel_chain",
        description="Parallel chain",
        type=TaskType.PARALLEL,
        nodes=[
            TaskNode(name="task1", task_file="tasks/t1.py"),
            TaskNode(name="task2", task_file="tasks/t2.py")
        ],
        max_parallel_tasks=2,
        timeout_seconds=60
    )
    assert chain.type == TaskType.PARALLEL
    assert chain.max_parallel_tasks == 2
    assert chain.timeout_seconds == 60
    
    # Conditional chain
    chain = TaskChain(
        name="conditional_chain",
        description="Conditional chain",
        type=TaskType.CONDITIONAL,
        nodes=[
            TaskNode(
                name="task1",
                task_file="tasks/t1.py",
                condition="status == 'ready'"
            )
        ]
    )
    assert chain.type == TaskType.CONDITIONAL
    assert chain.nodes[0].condition == "status == 'ready'"
    
    # Loop chain
    chain = TaskChain(
        name="loop_chain",
        description="Loop chain",
        type=TaskType.LOOP,
        nodes=[
            TaskNode(name="task1", task_file="tasks/t1.py")
        ],
        max_iterations=5,
        condition="counter < 5"
    )
    assert chain.type == TaskType.LOOP
    assert chain.max_iterations == 5
    assert chain.condition == "counter < 5"

def test_nested_chains():
    """Test creating nested task chains."""
    inner_chain = TaskChain(
        name="inner_chain",
        description="Inner chain",
        type=TaskType.SEQUENTIAL,
        nodes=[
            TaskNode(name="inner_task1", task_file="tasks/t1.py"),
            TaskNode(name="inner_task2", task_file="tasks/t2.py")
        ]
    )
    
    outer_chain = TaskChain(
        name="outer_chain",
        description="Outer chain",
        type=TaskType.PARALLEL,
        nodes=[
            inner_chain,
            TaskNode(name="outer_task", task_file="tasks/t3.py")
        ],
        max_parallel_tasks=2
    )
    
    assert len(outer_chain.nodes) == 2
    assert isinstance(outer_chain.nodes[0], TaskChain)
    assert isinstance(outer_chain.nodes[1], TaskNode)
    assert len(outer_chain.nodes[0].nodes) == 2

def test_workflow_engine():
    """Test workflow engine functionality."""
    engine = WorkflowEngine()
    
    # Test workflow registration
    workflow_config = {
        "name": "test_workflow",
        "description": "Test workflow",
        "type": "sequential",
        "nodes": [
            {
                "name": "task1",
                "task_file": "tasks/t1.py",
                "input_mapping": {"text": "{input}"},
                "output_mapping": {"result": "output"},
                "resources": {
                    "memory_mb": 1024,
                    "cpu_cores": 1.0
                }
            }
        ]
    }
    
    # Clear any existing workflows
    engine.workflows.clear()
    
    workflow = engine.register_workflow(workflow_config)
    assert workflow.name == "test_workflow"
    assert workflow.type == TaskType.SEQUENTIAL
    assert len(workflow.nodes) == 1
    assert workflow.nodes[0].resources.memory_mb == 1024
    
    # Test workflow listing
    workflows = engine.list_workflows()
    assert len(workflows) == 1
    assert workflows[0].name == "test_workflow" 