"""
Ollama Client Implementation

This module provides integration with Ollama's local LLM server for local models like Llama 2.
"""

import asyncio
import aiohttp
import json
import logging
from typing import List, Dict, Any, Optional


class OllamaClient:
    """
    Ollama client implementation.
    
    Provides integration with Ollama's local LLM server.
    Supports both chat completions and text completions.
    """
    
    def __init__(self):
        """
        Initialize Ollama client with hardcoded settings.
        """
        # Hardcoded settings for simplicity
        self.model = "llama2"
        self.base_url = "http://localhost:11434"
        self.api_url = f"{self.base_url}/api"
        
        # Parameters
        self.max_tokens = 1000
        self.temperature = 0.7
        self.top_p = 0.9
        self.top_k = 40
        self.repeat_penalty = 1.1
        
        # Logging
        self.logger = logging.getLogger(__name__)
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    def validate_messages(self, messages: List[Dict[str, str]]) -> bool:
        """
        Validate that messages are in the correct format.
        
        Args:
            messages: List of message dictionaries
            
        Returns:
            True if messages are valid, False otherwise
        """
        if not messages:
            return False
            
        for message in messages:
            if not isinstance(message, dict):
                return False
            if 'role' not in message or 'content' not in message:
                return False
            if message['role'] not in ['system', 'user', 'assistant']:
                return False
                
        return True
    
    async def chat(self, messages: List[Dict[str, str]], **kwargs) -> Dict[str, Any]:
        """
        Have a conversation with the LLM using multiple messages.
        
        Use this for conversations where you want to maintain context across
        multiple exchanges (system messages, user questions, assistant responses).
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            **kwargs: Additional parameters specific to Ollama
            
        Returns:
            Dictionary containing the completion response
            
        Raises:
            ValueError: If messages are not in valid format
            Exception: If API call fails
        """
        # Validate messages
        if not self.validate_messages(messages):
            raise ValueError("Invalid message format")
        
        # Messages are already in the correct format for Ollama
        
        try:
            # Prepare request parameters
            request_params = {
                "model": self.model,
                "messages": messages,
                "stream": False,
                "options": {
                    "num_predict": kwargs.get('max_tokens', self.max_tokens),
                    "temperature": kwargs.get('temperature', self.temperature),
                    "top_p": kwargs.get('top_p', self.top_p),
                    "top_k": kwargs.get('top_k', self.top_k),
                    "repeat_penalty": kwargs.get('repeat_penalty', self.repeat_penalty),
                }
            }
            
            # Make API call
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.api_url}/chat",
                    json=request_params,
                    timeout=aiohttp.ClientTimeout(total=120)  # 2 minute timeout
                ) as response:
                    if response.status != 200:
                        error_text = await response.text()
                        raise Exception(f"Ollama API error {response.status}: {error_text}")
                    
                    result = await response.json()
            
            # Extract response content
            content = result["message"]["content"]
            role = result["message"]["role"]
            
            # Return standardized response format
            return {
                "content": content,
                "role": role,
                "model": result["model"],
                "usage": {
                    "prompt_tokens": result.get("prompt_eval_count", 0),
                    "completion_tokens": result.get("eval_count", 0),
                    "total_tokens": result.get("prompt_eval_count", 0) + result.get("eval_count", 0)
                },
                "finish_reason": "stop"
            }
            
        except Exception as e:
            self.logger.error(f"Ollama API error: {str(e)}")
            raise Exception(f"Ollama API call failed: {str(e)}")
    
    async def ask(self, prompt: str, **kwargs) -> str:
        """
        Ask a simple question and get an answer.
        
        Use this for single questions where you don't need conversation context.
        This is simpler than chat() for basic Q&A.
        
        Args:
            prompt: Your question or prompt
            **kwargs: Additional parameters specific to Ollama
            
        Returns:
            The LLM's answer as a string
        """
        # Convert prompt to messages format
        messages = [{"role": "user", "content": prompt}]
        
        # Use chat completion
        response = await self.chat(messages, **kwargs)
        
        # Return just the content
        return response["content"]
    
    def get_model_info(self) -> Dict[str, Any]:
        """
        Get information about the current Ollama model.
        
        Returns:
            Dictionary containing model information
        """
        return {
            "model": self.model,
            "provider": "ollama",
            "base_url": self.base_url,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "top_p": self.top_p,
            "top_k": self.top_k,
            "repeat_penalty": self.repeat_penalty
        }
    
    async def test_connection(self) -> bool:
        """
        Test the connection to Ollama server.
        
        Returns:
            True if connection is successful, False otherwise
        """
        try:
            # Make a simple test call
            test_messages = [{"role": "user", "content": "Hello"}]
            await self.chat(test_messages, max_tokens=5)
            return True
        except Exception as e:
            self.logger.error(f"Ollama connection test failed: {str(e)}")
            return False
    
    async def list_models(self) -> List[str]:
        """
        List available models on the Ollama server.
        
        Returns:
            List of available model names
        """
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.api_url}/tags") as response:
                    if response.status != 200:
                        return []
                    
                    result = await response.json()
                    return [model["name"] for model in result.get("models", [])]
        except Exception:
            return []
