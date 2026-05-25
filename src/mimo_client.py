"""Xiaomi MiMo V2.5 API Client"""

import requests
from typing import Optional

class MiMoClient:
    BASE_URL = "https://api.xiaomimimo.com/v1"
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def analyze(self, prompt: str, context: str = "") -> str:
        """Send analysis request to MiMo V2.5"""
        payload = {
            "model": "mimo-v2.5-pro",
            "messages": [
                {"role": "system", "content": "You are an expert code analyst."},
                {"role": "user", "content": f"{context}\n\n{prompt}"}
            ],
            "temperature": 0.3,
            "max_tokens": 2000
        }
        
        response = requests.post(
            f"{self.BASE_URL}/chat/completions",
            headers=self.headers,
            json=payload,
            timeout=60
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
