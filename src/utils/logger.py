"""Logging utilities for workflow execution."""

import logging
from typing import Optional
import colorama
from colorama import Fore, Style

colorama.init()

class WorkflowLogger:
    """Custom logger for workflow execution with nice formatting."""
    
    LEVELS = {
        'DEBUG': {'color': Fore.CYAN, 'prefix': '🔍'},
        'INFO': {'color': Fore.GREEN, 'prefix': '✨'},
        'WARNING': {'color': Fore.YELLOW, 'prefix': '⚠️'},
        'ERROR': {'color': Fore.RED, 'prefix': '❌'},
        'CRITICAL': {'color': Fore.RED + Style.BRIGHT, 'prefix': '💥'}
    }
    
    def __init__(self, name: str, level: str = 'INFO', show_prefix: bool = True):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        self.show_prefix = show_prefix
        
        # Remove existing handlers
        self.logger.handlers = []
        
        # Add console handler with custom formatter
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(self._create_formatter())
        self.logger.addHandler(console_handler)
        
    def _create_formatter(self):
        """Create custom formatter for nice output."""
        return logging.Formatter('%(message)s')
        
    def _format_message(self, level: str, message: str, indent: int = 0) -> str:
        """Format message with color and prefix."""
        level_info = self.LEVELS.get(level, {'color': '', 'prefix': ''})
        prefix = f"{level_info['prefix']} " if self.show_prefix else ""
        indent_str = "  " * indent
        return f"{level_info['color']}{indent_str}{prefix}{message}{Style.RESET_ALL}"
        
    def debug(self, message: str, indent: int = 0):
        """Log debug message."""
        self.logger.debug(self._format_message('DEBUG', message, indent))
        
    def info(self, message: str, indent: int = 0):
        """Log info message."""
        self.logger.info(self._format_message('INFO', message, indent))
        
    def warning(self, message: str, indent: int = 0):
        """Log warning message."""
        self.logger.warning(self._format_message('WARNING', message, indent))
        
    def error(self, message: str, indent: int = 0):
        """Log error message."""
        self.logger.error(self._format_message('ERROR', message, indent))
        
    def critical(self, message: str, indent: int = 0):
        """Log critical message."""
        self.logger.critical(self._format_message('CRITICAL', message, indent))
        
    def section(self, title: str, indent: int = 0):
        """Log section header."""
        self.info(f"\n{'-'*40}", indent)
        self.info(f"{title}", indent)
        self.info(f"{'-'*40}\n", indent)
        
    def result(self, success: bool, message: str, indent: int = 0):
        """Log execution result."""
        if success:
            self.info(f"✅ {message}", indent)
        else:
            self.error(f"❌ {message}", indent)
            
    def context(self, context: dict, indent: int = 0):
        """Log context in a nice format."""
        self.debug("Context:", indent)
        for key, value in context.items():
            if isinstance(value, str) and len(value) > 50:
                value = value[:50] + "..."
            self.debug(f"{key}: {value}", indent + 1)
            
    def task_start(self, name: str, indent: int = 0):
        """Log task start."""
        self.info(f"Starting task: {name}", indent)
        
    def task_end(self, name: str, success: bool, indent: int = 0):
        """Log task end."""
        status = "completed" if success else "failed"
        self.info(f"Task {name} {status}", indent)
        
    def workflow_start(self, name: str):
        """Log workflow start."""
        self.section(f"Starting workflow: {name}")
        
    def workflow_end(self, name: str, success: bool):
        """Log workflow end."""
        status = "completed successfully" if success else "failed"
        self.section(f"Workflow {name} {status}")

# Create default logger
logger = WorkflowLogger('workflow') 