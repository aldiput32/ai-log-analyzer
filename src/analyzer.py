"""Core analysis engine for Log Analysis"""

from pathlib import Path
from typing import Dict, List, Any

class Analyzer:
    def __init__(self, mimo_client):
        self.client = mimo_client
    
    def analyze(self, path: Path) -> Dict[str, Any]:
        """Analyze code at given path"""
        results = {
            "path": str(path),
            "findings": [],
            "summary": "",
            "score": 0
        }
        
        if path.is_file():
            results["findings"] = self._analyze_file(path)
        elif path.is_dir():
            for file in path.rglob("*.py"):
                results["findings"].extend(self._analyze_file(file))
        
        results["summary"] = self._generate_summary(results["findings"])
        return results
    
    def _analyze_file(self, file_path: Path) -> List[Dict]:
        """Analyze single file using MiMo"""
        content = file_path.read_text(errors="ignore")
        if not content.strip():
            return []
        
        prompt = self._build_prompt(content)
        response = self.client.analyze(prompt, context=f"File: {file_path}")
        
        return [{
            "file": str(file_path),
            "analysis": response,
            "type": "log analysis"
        }]
    
    def _build_prompt(self, content: str) -> str:
        """Build analysis prompt - override in subclasses"""
        return f"Analyze this code for log analysis:\n\n{content}"
    
    def _generate_summary(self, findings: List[Dict]) -> str:
        """Generate summary from findings"""
        if not findings:
            return "No issues found."
        return f"Found {len(findings)} items requiring attention."
