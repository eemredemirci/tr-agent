"""Logging utility for workflow execution."""

import logging
import sys
from typing import Dict, Any, Optional
from colorama import init, Fore, Style
import textwrap

# Initialize colorama
init()

class WorkflowLogger:
    """Logger for workflow execution with colored output and chunk support."""
    
    COLORS = {
        logging.DEBUG: Fore.CYAN,
        logging.INFO: Fore.GREEN,
        logging.WARNING: Fore.YELLOW,
        logging.ERROR: Fore.RED,
        logging.CRITICAL: Fore.RED + Style.BRIGHT
    }
    
    PREFIXES = {
        logging.DEBUG: "🔍 DEBUG",
        logging.INFO: "ℹ️ INFO",
        logging.WARNING: "⚠️ WARNING",
        logging.ERROR: "❌ ERROR",
        logging.CRITICAL: "🚨 CRITICAL"
    }
    
    def __init__(self, level: int = logging.INFO, chunk_size: int = 2000):
        """Initialize logger with chunk support."""
        self.level = level
        self.chunk_size = chunk_size
        
        # Create logger
        self.logger = logging.getLogger("workflow")
        self.logger.setLevel(level)
        
        # Remove all existing handlers
        self.logger.handlers = []
        
        # Create console handler with colored formatter
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(self._create_formatter())
        self.logger.addHandler(handler)
        
        # Prevent propagation to root logger
        self.logger.propagate = False
        
    def _create_formatter(self) -> logging.Formatter:
        """Create colored formatter."""
        return logging.Formatter(
            fmt="%(color)s%(prefix)s%(reset)s %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        
    def _chunk_message(self, msg: str) -> list[str]:
        """Split message into chunks."""
        # Split into paragraphs first
        paragraphs = msg.split('\n\n')
        chunks = []
        current_chunk = []
        current_length = 0
        
        for para in paragraphs:
            # Wrap long paragraphs
            wrapped = textwrap.fill(para, width=100, replace_whitespace=False)
            para_lines = wrapped.split('\n')
            
            for line in para_lines:
                if current_length + len(line) > self.chunk_size:
                    # Current chunk is full, start a new one
                    chunks.append('\n'.join(current_chunk))
                    current_chunk = [line]
                    current_length = len(line)
                else:
                    current_chunk.append(line)
                    current_length += len(line)
        
        # Add the last chunk
        if current_chunk:
            chunks.append('\n'.join(current_chunk))
            
        return chunks
        
    def _log(self, level: int, msg: str, *args, **kwargs):
        """Log message with color and prefix, handling chunks."""
        if self.logger.isEnabledFor(level):
            color = self.COLORS.get(level, "")
            prefix = self.PREFIXES.get(level, "LOG")
            
            # Format message
            if args:
                msg = msg % args
                
            # Split into chunks if needed
            chunks = self._chunk_message(msg)
            
            for i, chunk in enumerate(chunks):
                # Add chunk indicator if multiple chunks
                if len(chunks) > 1:
                    chunk_indicator = f" (Bölüm {i+1}/{len(chunks)})"
                else:
                    chunk_indicator = ""
                    
                # Create log record
                record = logging.LogRecord(
                    name=self.logger.name,
                    level=level,
                    pathname="",
                    lineno=0,
                    msg=chunk + chunk_indicator,
                    args=(),
                    exc_info=None
                )
                
                record.color = color
                record.prefix = prefix
                record.reset = Style.RESET_ALL
                
                self.logger.handle(record)
                
    def debug(self, msg: str, *args, **kwargs):
        """Log debug message with chunk support."""
        self._log(logging.DEBUG, msg, *args, **kwargs)
        
    def info(self, msg: str, *args, **kwargs):
        """Log info message with chunk support."""
        self._log(logging.INFO, msg, *args, **kwargs)
        
    def warning(self, msg: str, *args, **kwargs):
        """Log warning message with chunk support."""
        self._log(logging.WARNING, msg, *args, **kwargs)
        
    def error(self, msg: str, *args, **kwargs):
        """Log error message with chunk support."""
        self._log(logging.ERROR, msg, *args, **kwargs)
        
    def critical(self, msg: str, *args, **kwargs):
        """Log critical message with chunk support."""
        self._log(logging.CRITICAL, msg, *args, **kwargs)
        
    def section(self, title: str, indent: int = 0):
        """Log section header."""
        separator = "=" * 40
        self.info(f"\n{separator}")
        self.info(f"{' ' * indent}{title}")
        self.info(f"{separator}\n")
        
    def result(self, success: bool, message: str, indent: int = 0):
        """Log execution result."""
        prefix = "✅" if success else "❌"
        self.info(f"{' ' * indent}{prefix} {message}")
        
    def context(self, context: dict, indent: int = 0):
        """Log context in a structured way."""
        self.debug("Bağlam:")
        for key, value in context.items():
            if isinstance(value, str) and len(value) > 50:
                value = value[:50] + "..."
            self.debug(f"{' ' * indent}{key}: {value}")
            
    def task_start(self, name: str, indent: int = 0):
        """Log task start."""
        self.info(f"{' ' * indent}⚡ Görev başlatılıyor: {name}")
        
    def task_end(self, name: str, success: bool, indent: int = 0):
        """Log task end."""
        status = "tamamlandı" if success else "başarısız oldu"
        prefix = "✅" if success else "❌"
        self.info(f"{' ' * indent}{prefix} Görev {name} {status}")
        
    def workflow_start(self, name: str):
        """Log workflow start."""
        self.section(f"İş Akışı Başlatılıyor: {name}")
        
    def workflow_end(self, name: str, success: bool):
        """Log workflow end."""
        status = "başarıyla tamamlandı" if success else "başarısız oldu"
        self.section(f"İş Akışı {name} {status}")

# Create default logger
logger = WorkflowLogger() 