"""
Kod analiz aracı.
Bu araç, verilen kodu analiz eder ve çeşitli metrikler sunar.
"""

import ast
from typing import Dict, Any, List
import json

def analyze_code(code: str, metrics: List[str] = None) -> Dict[str, Any]:
    """
    Verilen kodu analiz eder ve istenen metrikleri hesaplar.
    
    Parametreler:
        code (str): Analiz edilecek Python kodu
        metrics (List[str]): Hesaplanacak metrikler listesi
        
    Dönüş:
        Dict[str, Any]: Hesaplanan metrikler
    """
    if metrics is None:
        metrics = ["complexity", "lines", "functions", "classes"]
        
    result = {}
    
    try:
        tree = ast.parse(code)
        
        if "complexity" in metrics:
            result["complexity"] = {
                "cyclomatic": _calculate_cyclomatic_complexity(tree),
                "cognitive": _calculate_cognitive_complexity(tree)
            }
            
        if "lines" in metrics:
            result["lines"] = {
                "total": len(code.splitlines()),
                "code": len([l for l in code.splitlines() if l.strip() and not l.strip().startswith("#")]),
                "comments": len([l for l in code.splitlines() if l.strip().startswith("#")])
            }
            
        if "functions" in metrics:
            functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
            result["functions"] = {
                "count": len(functions),
                "names": [f.name for f in functions],
                "parameters": {f.name: len(f.args.args) for f in functions}
            }
            
        if "classes" in metrics:
            classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
            result["classes"] = {
                "count": len(classes),
                "names": [c.name for c in classes],
                "methods": {c.name: len([n for n in ast.walk(c) if isinstance(n, ast.FunctionDef)]) for c in classes}
            }
            
        return {
            "success": True,
            "metrics": result
        }
        
    except SyntaxError as e:
        return {
            "success": False,
            "error": f"Syntax error: {str(e)}"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

def _calculate_cyclomatic_complexity(tree: ast.AST) -> int:
    """McCabe cyclomatic complexity hesaplar."""
    complexity = 1  # Base complexity
    
    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.While, ast.For, ast.Assert)):
            complexity += 1
        elif isinstance(node, ast.Try):
            complexity += len(node.handlers) + len(node.finalbody)
            
    return complexity

def _calculate_cognitive_complexity(tree: ast.AST) -> int:
    """Cognitive complexity hesaplar."""
    complexity = 0
    nesting_level = 0
    
    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.While, ast.For)):
            complexity += 1 + nesting_level
            nesting_level += 1
        elif isinstance(node, ast.Try):
            complexity += 1 + nesting_level
            nesting_level += 1
            
    return complexity

# Tool yapılandırması
TOOL_CONFIG = {
    "name": "code_analyzer",
    "description": "Python kodunu analiz eder ve çeşitli metrikler sunar",
    "function": analyze_code,
    "parameters": {
        "code": "str",
        "metrics": "Optional[List[str]]"
    },
    "example_usage": '''
# Kod analizi yap
result = code_analyzer(
    code="""
def example(a, b):
    if a > b:
        return a
    return b
""",
    metrics=["complexity", "lines", "functions"]
)
'''
}

if __name__ == "__main__":
    # Test kodu
    test_code = """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

class Calculator:
    def add(self, a, b):
        return a + b
        
    def subtract(self, a, b):
        return a - b
"""
    
    result = analyze_code(test_code)
    print("Analiz Sonucu:")
    print(json.dumps(result, indent=2)) 