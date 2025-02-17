"""Pytest configuration and common fixtures."""

import pytest
import os
import shutil
import asyncio
from typing import Generator
import sys

# Get the absolute path of the project root directory
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# Add the project root directory to the Python path
sys.path.append(project_root)

@pytest.fixture(scope="function")
def event_loop():
    """Create an event loop for async tests."""
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(autouse=True)
def clean_test_files():
    """Clean up test files before and after each test."""
    # Clean before test
    if os.path.exists("test_workflows"):
        shutil.rmtree("test_workflows")
    if os.path.exists("test_logs"):
        shutil.rmtree("test_logs")
        
    # Run test
    yield
    
    # Clean after test
    if os.path.exists("test_workflows"):
        shutil.rmtree("test_workflows")
    if os.path.exists("test_logs"):
        shutil.rmtree("test_logs") 