#!/usr/bin/env python3
"""
Intelligent log analysis tool that detects anomalies and suggests fixes using Xiaomi MiMo V2.5
"""

import os
import sys
import json
import argparse
from pathlib import Path

# Import core modules
from src.analyzer import Analyzer
from src.mimo_client import MiMoClient
from src.reporter import Reporter

def main():
    parser = argparse.ArgumentParser(description="Intelligent log analysis tool that detects anomalies and suggests fixes using Xiaomi MiMo V2.5")
    parser.add_argument("path", help="Path to analyze")
    parser.add_argument("--output", "-o", help="Output file path")
    parser.add_argument("--format", "-f", choices=["json", "text", "markdown"], default="text")
    parser.add_argument("--api-key", help="MiMo API key (or set MIMO_API_KEY env)")
    args = parser.parse_args()
    
    api_key = args.api_key or os.getenv("MIMO_API_KEY")
    if not api_key:
        print("Error: Set MIMO_API_KEY or use --api-key")
        sys.exit(1)
    
    # Initialize components
    client = MiMoClient(api_key)
    analyzer = Analyzer(client)
    reporter = Reporter(format=args.format)
    
    # Run analysis
    path = Path(args.path)
    if not path.exists():
        print(f"Error: Path {path} does not exist")
        sys.exit(1)
    
    results = analyzer.analyze(path)
    
    # Generate report
    report = reporter.generate(results)
    
    # Output
    if args.output:
        Path(args.output).write_text(report)
        print(f"Report saved to {args.output}")
    else:
        print(report)

if __name__ == "__main__":
    main()
