"""
AI araçları genişletme sistemi.
Bu modül, kullanıcıların AI yeteneklerini özel araçlarla genişletmesine olanak sağlar.
"""

from typing import Dict, Any, Callable, List, Optional
from dataclasses import dataclass
import inspect
import json
import os

@dataclass
class AITool:
    name: str
    description: str
    function: Callable
    parameters: Dict[str, Any]
    example_usage: str
    version: str = "1.0.0"
    
class AIToolRegistry:
    def __init__(self, tools_dir: str = "~/.tr-agent/tools"):
        self.tools_dir = os.path.expanduser(tools_dir)
        self.tools: Dict[str, AITool] = {}
        self._load_tools()
        
    def register_tool(self, tool: AITool) -> None:
        """Yeni bir AI aracı kaydeder."""
        if tool.name in self.tools:
            raise ValueError(f"'{tool.name}' adlı araç zaten kayıtlı")
            
        self.tools[tool.name] = tool
        self._save_tools()
        
    def get_tool(self, name: str) -> AITool:
        """Kayıtlı bir aracı getirir."""
        if name not in self.tools:
            raise KeyError(f"'{name}' adlı araç bulunamadı")
        return self.tools[name]
        
    def list_tools(self) -> List[Dict[str, Any]]:
        """Kayıtlı araçların listesini döndürür."""
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "parameters": tool.parameters,
                "example_usage": tool.example_usage,
                "version": tool.version
            }
            for tool in self.tools.values()
        ]
        
    def _load_tools(self) -> None:
        """Kayıtlı araçları yükler."""
        if not os.path.exists(self.tools_dir):
            os.makedirs(self.tools_dir)
            return
            
        for filename in os.listdir(self.tools_dir):
            if filename.endswith(".py"):
                try:
                    tool_path = os.path.join(self.tools_dir, filename)
                    tool = self._load_tool_from_file(tool_path)
                    if tool:
                        self.tools[tool.name] = tool
                except Exception as e:
                    print(f"Uyarı: {filename} yüklenemedi: {str(e)}")
                    
    def _load_tool_from_file(self, file_path: str) -> Optional[AITool]:
        """Bir dosyadan AI aracı yükler."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
                
            # Güvenli bir yerel ortam oluştur
            local_env = {}
            exec(code, {}, local_env)
            
            # Tool tanımını kontrol et
            if "TOOL_CONFIG" not in local_env:
                return None
                
            config = local_env["TOOL_CONFIG"]
            if not all(k in config for k in ["name", "description", "function", "parameters", "example_usage"]):
                return None
                
            return AITool(
                name=config["name"],
                description=config["description"],
                function=config["function"],
                parameters=config["parameters"],
                example_usage=config["example_usage"],
                version=config.get("version", "1.0.0")
            )
            
        except Exception as e:
            print(f"Uyarı: {file_path} yüklenirken hata: {str(e)}")
            return None
            
    def _save_tools(self) -> None:
        """Araçları dosya sistemine kaydeder."""
        if not os.path.exists(self.tools_dir):
            os.makedirs(self.tools_dir)
            
        for tool in self.tools.values():
            file_path = os.path.join(self.tools_dir, f"{tool.name}.py")
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(f'''"""
{tool.description}
"""

def {tool.name}({", ".join(tool.parameters.keys())}) -> Any:
    {inspect.getsource(tool.function)}

TOOL_CONFIG = {{
    "name": "{tool.name}",
    "description": "{tool.description}",
    "function": {tool.name},
    "parameters": {json.dumps(tool.parameters, indent=4)},
    "example_usage": """{tool.example_usage}""",
    "version": "{tool.version}"
}}
''')
            except Exception as e:
                print(f"Uyarı: {tool.name} kaydedilirken hata: {str(e)}")
                
# Örnek kullanım:
if __name__ == "__main__":
    # Örnek bir araç tanımla
    def analyze_code_complexity(code: str, metrics: List[str] = None) -> Dict[str, Any]:
        """Kod karmaşıklığını analiz eder."""
        # Örnek implementasyon
        return {
            "cyclomatic_complexity": 5,
            "cognitive_complexity": 3,
            "lines_of_code": len(code.splitlines())
        }
        
    # Aracı kaydet
    tool = AITool(
        name="code_complexity_analyzer",
        description="Verilen kodun karmaşıklığını analiz eder",
        function=analyze_code_complexity,
        parameters={
            "code": "str",
            "metrics": "List[str]"
        },
        example_usage='''
# Kod karmaşıklığını analiz et
result = code_complexity_analyzer(
    code="def example(): return True",
    metrics=["cyclomatic", "cognitive"]
)
'''
    )
    
    # Registry oluştur ve aracı kaydet
    registry = AIToolRegistry()
    registry.register_tool(tool)
    
    # Kayıtlı araçları listele
    print("Kayıtlı Araçlar:")
    for tool_info in registry.list_tools():
        print(f"\n- {tool_info['name']} (v{tool_info['version']})")
        print(f"  {tool_info['description']}")
        print(f"  Parametreler: {tool_info['parameters']}") 