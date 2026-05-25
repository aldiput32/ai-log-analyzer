# Ai Log Analyzer

Intelligent log analysis tool that detects anomalies and suggests fixes using Xiaomi MiMo V2.5

## Features

- Pattern recognition\n- Anomaly detection\n- Root cause analysis\n- Alert generation

## Installation

```bash
git clone https://github.com/aldiput32/ai-log-analyzer.git
cd ai-log-analyzer
pip install -r requirements.txt
```

## Usage

```bash
# Set your MiMo API key
export MIMO_API_KEY="your-api-key"

# Analyze a file
python main.py path/to/file.py

# Analyze a directory
python main.py path/to/project/

# Output as JSON
python main.py path/to/code/ -f json -o report.json
```

## Configuration

Create `.env` file:
```
MIMO_API_KEY=your-api-key-here
```

## Powered By

This tool uses [Xiaomi MiMo V2.5](https://platform.xiaomimimo.com) for intelligent code analysis.

## License

MIT
