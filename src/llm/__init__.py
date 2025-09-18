"""
LLM Integration Module

This module provides integration with Ollama for local LLM functionality:
- Ollama (Local LLM server with models like Llama 2)
"""

from .ollama_client import OllamaClient

__all__ = ["OllamaClient"]
