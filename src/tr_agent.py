#!/usr/bin/env python3
"""
TR-Agent: AI Task Execution Tool
"""

import argparse
import importlib.util
import json
import os
import sys
import asyncio
from typing import Dict, Any, Optional, List
from dataclasses import dataclass

from google.generativeai import GenerativeModel
import google.generativeai as genai
import openai

from ai_tools import AIToolRegistry, AITool
from task_chain import WorkflowEngine, TaskChain
from workflow_executor import WorkflowExecutor

@dataclass
class TaskResult:
    success: bool
    output: Dict[str, Any]
    error: Optional[str] = None

class TRAgent:
    def __init__(self):
        """Initialize the TR Agent."""
        self.task_cache = {}
        self.config = self._load_config()
        self._setup_providers()
        self.tool_registry = AIToolRegistry()

    def _load_config(self) -> Dict[str, Any]:
        """Yapılandırma dosyasını yükler."""
        config_path = os.path.expanduser("~/.tr-agent/config.json")
        if os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def _setup_providers(self):
        """AI sağlayıcılarını yapılandırır."""
        if "gemini" in self.config:
            genai.configure(api_key=self.config["gemini"]["api_key"])
        if "openai" in self.config:
            openai.api_key = self.config["openai"]["api_key"]

    def _load_task(self, task_file: str) -> tuple[Dict[str, Any], Dict[str, Any]]:
        """Görev dosyasını yükler."""
        spec = importlib.util.spec_from_file_location("task", task_file)
        if not spec or not spec.loader:
            raise ImportError(f"Görev dosyası yüklenemedi: {task_file}")
        
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        if not hasattr(module, "AI_CONFIG") or not hasattr(module, "TASK_CONFIG"):
            raise ValueError("Görev dosyası AI_CONFIG ve TASK_CONFIG içermelidir")

        return module.AI_CONFIG, module.TASK_CONFIG

    def _run_gemini(self, prompt: str, config: Dict[str, Any], tools: Optional[List[AITool]] = None) -> str:
        """Gemini API ile görevi çalıştırır."""
        model = GenerativeModel(
            model_name=config.get("model", "gemini-pro"),
            temperature=config.get("temperature", 0.7)
        )
        
        # Araçları hazırla
        if tools:
            tool_descriptions = []
            for tool in tools:
                tool_descriptions.append(f"""
                Tool: {tool.name}
                Description: {tool.description}
                Parameters: {tool.parameters}
                Example: {tool.example_usage}
                """)
            
            # Prompt'a araç bilgilerini ekle
            prompt = f"""You have access to the following tools:

{chr(10).join(tool_descriptions)}

Please use these tools when appropriate in your response.

User Query: {prompt}"""
        
        response = model.generate_content(prompt)
        return response.text

    def _run_openai(self, prompt: str, config: Dict[str, Any], tools: Optional[List[AITool]] = None) -> str:
        """OpenAI API ile görevi çalıştırır."""
        messages = []
        
        # Araçları hazırla
        if tools:
            tool_descriptions = []
            for tool in tools:
                tool_descriptions.append(f"""
                Tool: {tool.name}
                Description: {tool.description}
                Parameters: {tool.parameters}
                Example: {tool.example_usage}
                """)
            
            # Sistem mesajı olarak araç bilgilerini ekle
            messages.append({
                "role": "system",
                "content": f"""You have access to the following tools:

{chr(10).join(tool_descriptions)}

Please use these tools when appropriate in your response."""
            })
        
        # Kullanıcı mesajını ekle
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        response = openai.ChatCompletion.create(
            model=config.get("model", "gpt-3.5-turbo"),
            messages=messages,
            temperature=config.get("temperature", 0.7),
            max_tokens=config.get("max_tokens", 1000)
        )
        return response.choices[0].message.content

    def run_task(self, task_file: str, input_data: Dict[str, Any], verbose: bool = False) -> TaskResult:
        """Execute a task with the given input data."""
        try:
            # Load task module
            if task_file not in self.task_cache:
                if verbose:
                    print(f"Loading task module: {task_file}")
                    
                spec = importlib.util.spec_from_file_location("task", task_file)
                if not spec or not spec.loader:
                    raise ImportError(f"Could not load task file: {task_file}")
                    
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                self.task_cache[task_file] = module
                
            module = self.task_cache[task_file]
            
            # Validate task configuration
            if not hasattr(module, "TASK_CONFIG"):
                raise ValueError("Task module must define TASK_CONFIG")
                
            if not hasattr(module, "AI_CONFIG"):
                raise ValueError("Task module must define AI_CONFIG")
                
            # Execute task
            if verbose:
                print(f"Executing task: {module.TASK_CONFIG['name']}")
                print(f"Input data: {input_data}")
                
            # TODO: Implement actual task execution with AI model
            # For now, just return a simulated result
            output = {
                "result": f"Simulated output for {module.TASK_CONFIG['name']}",
                "input_received": input_data
            }
            
            return TaskResult(success=True, output=output)
            
        except Exception as e:
            if verbose:
                print(f"Task execution failed: {str(e)}")
                
            return TaskResult(
                success=False,
                output={},
                error=str(e)
            )

def main():
    parser = argparse.ArgumentParser(description="TR-Agent: AI Task Execution Tool")
    subparsers = parser.add_subparsers(dest="command", help="Komutlar")
    
    # run komutu
    run_parser = subparsers.add_parser("run", help="Görevi çalıştır")
    run_parser.add_argument("task_file", help="Görev dosyası yolu")
    run_parser.add_argument("--input", required=True, help="Görev girdisi")
    run_parser.add_argument("--verbose", action="store_true", help="Detaylı çıktı")
    
    # tools komutu
    tools_parser = subparsers.add_parser("tools", help="AI araçlarını yönet")
    tools_subparsers = tools_parser.add_subparsers(dest="tools_command", help="Araç komutları")
    
    # tools list
    tools_subparsers.add_parser("list", help="Kayıtlı araçları listele")
    
    # tools add
    tools_add_parser = tools_subparsers.add_parser("add", help="Yeni araç ekle")
    tools_add_parser.add_argument("tool_file", help="Araç Python dosyası")
    
    # workflow komutu
    workflow_parser = subparsers.add_parser("workflow", help="İş akışlarını yönet")
    workflow_subparsers = workflow_parser.add_subparsers(dest="workflow_command", help="İş akışı komutları")
    
    # workflow list
    workflow_subparsers.add_parser("list", help="Kayıtlı iş akışlarını listele")
    
    # workflow add
    workflow_add_parser = workflow_subparsers.add_parser("add", help="Yeni iş akışı ekle")
    workflow_add_parser.add_argument("workflow_file", help="İş akışı JSON dosyası")
    
    # workflow run
    workflow_run_parser = workflow_subparsers.add_parser("run", help="İş akışı çalıştır")
    workflow_run_parser.add_argument("workflow_name", help="İş akışı adı")
    workflow_run_parser.add_argument("--input", required=True, help="İş akışı girdisi (JSON)")
    workflow_run_parser.add_argument("--verbose", action="store_true", help="Detaylı çıktı")
    
    args = parser.parse_args()

    try:
        agent = TRAgent()
        
        if args.command == "run":
            result = agent.run_task(args.task_file, args.input, args.verbose)
            print("\nSonuç:")
            print(result)
            
        elif args.command == "tools":
            if args.tools_command == "list":
                tools = agent.tool_registry.list_tools()
                if tools:
                    print("Kayıtlı AI Araçları:")
                    for tool in tools:
                        print(f"\n- {tool['name']} (v{tool['version']})")
                        print(f"  {tool['description']}")
                        print(f"  Parametreler: {tool['parameters']}")
                else:
                    print("Kayıtlı araç bulunamadı")
                    
            elif args.tools_command == "add":
                try:
                    with open(args.tool_file, 'r', encoding='utf-8') as f:
                        code = f.read()
                        
                    # Güvenli bir yerel ortam oluştur
                    local_env = {}
                    exec(code, {}, local_env)
                    
                    if "TOOL_CONFIG" not in local_env:
                        raise ValueError("TOOL_CONFIG bulunamadı")
                        
                    config = local_env["TOOL_CONFIG"]
                    tool = AITool(**config)
                    agent.tool_registry.register_tool(tool)
                    print(f"'{tool.name}' aracı başarıyla eklendi")
                    
                except Exception as e:
                    print(f"Hata: {str(e)}")
                    sys.exit(1)
                    
        elif args.command == "workflow":
            engine = WorkflowEngine()
            executor = WorkflowExecutor(agent)
            
            if args.workflow_command == "list":
                workflows = engine.list_workflows()
                if workflows:
                    print("Kayıtlı İş Akışları:")
                    for wf in workflows:
                        print(f"\n- {wf['name']}")
                        print(f"  {wf['description']}")
                        print(f"  Tip: {wf['type']}")
                        print(f"  Düğüm sayısı: {wf['node_count']}")
                else:
                    print("Kayıtlı iş akışı bulunamadı")
                    
            elif args.workflow_command == "add":
                try:
                    with open(args.workflow_file, 'r', encoding='utf-8') as f:
                        workflow = json.load(f)
                        
                    chain = engine.register_workflow(workflow)
                    print(f"'{chain.name}' iş akışı başarıyla eklendi")
                    
                except Exception as e:
                    print(f"Hata: {str(e)}")
                    sys.exit(1)
                    
            elif args.workflow_command == "run":
                try:
                    workflow = engine.get_workflow(args.workflow_name)
                    with open(args.input, 'r', encoding='utf-8') as f:
                        input_data = json.load(f)
                        
                    result = asyncio.run(executor.execute_workflow(workflow, input_data, args.verbose))
                    print("\nSonuç:")
                    print(json.dumps(result, indent=2))
                    
                except Exception as e:
                    print(f"Hata: {str(e)}")
                    sys.exit(1)
                    
    except Exception as e:
        print(f"Hata: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main() 