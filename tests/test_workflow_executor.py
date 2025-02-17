"""Test suite for workflow executor functionality."""

import pytest
import asyncio
from src.workflow_executor import WorkflowExecutor, SystemResources
from src.task_chain import (
    TaskType,
    TaskPriority,
    ResourceRequirements,
    TaskNode,
    TaskChain
)

@pytest.fixture
def executor():
    """Create a workflow executor instance for testing."""
    return WorkflowExecutor()

@pytest.fixture
def sample_chain():
    """Create a sample task chain for testing."""
    return TaskChain(
        name="test_chain",
        description="Test chain",
        type=TaskType.SEQUENTIAL,
        nodes=[
            TaskNode(
                name="task1",
                task_file="./tasks/t1.py",
                input_mapping={"text": "{input}"},
                output_mapping={"result": "output1"}
            ),
            TaskNode(
                name="task2",
                task_file="./tasks/t2.py",
                input_mapping={"text": "{output1}"},
                output_mapping={"result": "output2"}
            )
        ]
    )

def test_system_resources(executor):
    """Test system resource information retrieval."""
    assert isinstance(executor.system_resources, SystemResources)
    assert executor.system_resources.available_memory_mb > 0
    assert executor.system_resources.available_cpu_cores > 0

def test_resource_check(executor):
    """Test resource requirement checking."""
    # Test with adequate resources
    requirements = ResourceRequirements(
        memory_mb=100,
        cpu_cores=0.5
    )
    assert executor._check_resources(requirements)
    
    # Test with excessive resources
    requirements = ResourceRequirements(
        memory_mb=999999999,
        cpu_cores=999999.0
    )
    assert not executor._check_resources(requirements)

@pytest.mark.asyncio
async def test_execute_sequential(executor, sample_chain):
    """Test sequential workflow execution."""
    result = await executor.execute_workflow(
        sample_chain,
        {"input": "test input"},
        verbose=True
    )
    assert result["success"]
    assert "output1" in executor.context
    assert "output2" in executor.context

@pytest.mark.asyncio
async def test_execute_parallel(executor):
    """Test parallel workflow execution."""
    chain = TaskChain(
        name="parallel_chain",
        description="Parallel test chain",
        type=TaskType.PARALLEL,
        nodes=[
            TaskNode(
                name="task1",
                task_file="./tasks/t1.py",
                input_mapping={"text": "{input}"},
                output_mapping={"result": "output1"}
            ),
            TaskNode(
                name="task2",
                task_file="./tasks/t2.py",
                input_mapping={"text": "{input}"},
                output_mapping={"result": "output2"}
            )
        ],
        max_parallel_tasks=2
    )
    
    result = await executor.execute_workflow(
        chain,
        {"input": "test input"},
        verbose=True
    )
    assert result["success"]
    assert "output1" in executor.context
    assert "output2" in executor.context

@pytest.mark.asyncio
async def test_execute_conditional(executor):
    """Test conditional workflow execution."""
    chain = TaskChain(
        name="conditional_chain",
        description="Conditional test chain",
        type=TaskType.CONDITIONAL,
        nodes=[
            TaskNode(
                name="task1",
                task_file="./tasks/t1.py",
                condition="status == 'ready'",
                input_mapping={"text": "{input}"},
                output_mapping={"result": "output"}
            )
        ]
    )
    
    # Test when condition is false
    result = await executor.execute_workflow(
        chain,
        {"input": "test input", "status": "not_ready"},
        verbose=True
    )
    assert result["success"]
    assert "output" not in executor.context
    
    # Test when condition is true
    result = await executor.execute_workflow(
        chain,
        {"input": "test input", "status": "ready"},
        verbose=True
    )
    assert result["success"]
    assert "output" in executor.context

@pytest.mark.asyncio
async def test_execute_loop(executor):
    """Test loop workflow execution."""
    chain = TaskChain(
        name="loop_chain",
        description="Loop test chain",
        type=TaskType.LOOP,
        nodes=[
            TaskNode(
                name="task1",
                task_file="./tasks/t1.py",
                input_mapping={"text": "{input}", "counter": "{counter}"},
                output_mapping={"result": "output"}
            )
        ],
        max_iterations=3,
        condition="counter < 3"
    )
    
    result = await executor.execute_workflow(
        chain,
        {"input": "test input", "counter": 0},
        verbose=True
    )
    assert result["success"]
    assert len(result["iterations"]) == 3

@pytest.mark.asyncio
async def test_error_handling(executor):
    """Test error handling in workflow execution."""
    chain = TaskChain(
        name="error_chain",
        description="Error test chain",
        type=TaskType.SEQUENTIAL,
        nodes=[
            TaskNode(
                name="failing_task",
                task_file="tasks/fail.py",
                error_handler="tasks/error_handler.py",
                retry_count=2,
                retry_delay_seconds=1
            )
        ]
    )
    
    result = await executor.execute_workflow(
        chain,
        {"input": "test input"},
        verbose=True
    )
    assert not result["success"]
    assert "error" in result

@pytest.mark.asyncio
async def test_resource_limits(executor):
    """Test resource limit enforcement."""
    chain = TaskChain(
        name="resource_chain",
        description="Resource test chain",
        type=TaskType.SEQUENTIAL,
        nodes=[
            TaskNode(
                name="resource_heavy_task",
                task_file="./tasks/heavy.py",
                resources=ResourceRequirements(
                    memory_mb=999999999,
                    cpu_cores=999999.0
                )
            )
        ]
    )
    
    result = await executor.execute_workflow(
        chain,
        {"input": "test input"},
        verbose=True
    )
    assert not result["success"]
    assert "Insufficient resources" in result["error"]

@pytest.mark.asyncio
async def test_timeout_handling(executor):
    """Test timeout handling in workflow execution."""
    chain = TaskChain(
        name="timeout_chain",
        description="Timeout test chain",
        type=TaskType.SEQUENTIAL,
        nodes=[
            TaskNode(
                name="slow_task",
                task_file="./tasks/slow.py",
                resources=ResourceRequirements(
                    timeout_seconds=1
                )
            )
        ],
        timeout_seconds=2
    )
    
    result = await executor.execute_workflow(
        chain,
        {"input": "test input"},
        verbose=True
    )
    assert not result["success"]
    assert "timeout" in result["error"].lower() 