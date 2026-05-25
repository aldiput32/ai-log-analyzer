"""Report generation utilities"""

import json
from typing import Dict, Any

class Reporter:
    def __init__(self, format: str = "text"):
        self.format = format
    
    def generate(self, results: Dict[str, Any]) -> str:
        """Generate report in specified format"""
        if self.format == "json":
            return self._to_json(results)
        elif self.format == "markdown":
            return self._to_markdown(results)
        else:
            return self._to_text(results)
    
    def _to_json(self, results: Dict[str, Any]) -> str:
        return json.dumps(results, indent=2)
    
    def _to_text(self, results: Dict[str, Any]) -> str:
        lines = [
            f"Analysis Report: {results['path']}",
            "=" * 50,
            f"Findings: {len(results['findings'])}",
            f"Summary: {results['summary']}",
            "",
        ]
        
        for i, finding in enumerate(results["findings"], 1):
            lines.append(f"{i}. {finding['file']}")
            lines.append(f"   {finding['analysis'][:200]}...")
            lines.append("")
        
        return "\n".join(lines)
    
    def _to_markdown(self, results: Dict[str, Any]) -> str:
        md = [
            f"# Analysis Report",
            f"**Path:** {results['path']}",
            f"**Findings:** {len(results['findings'])}",
            "",
            "## Summary",
            results["summary"],
            "",
            "## Details",
        ]
        
        for i, finding in enumerate(results["findings"], 1):
            md.append(f"### {i}. {finding['file']}")
            md.append(finding["analysis"])
            md.append("")
        
        return "\n".join(md)
