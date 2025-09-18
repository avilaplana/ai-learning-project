"""
Basic LLM Demo with Ollama

This script demonstrates basic usage of our Ollama client with Llama 2.
Run this script to test your Ollama setup and see the LLM in action.
"""

import asyncio
import sys
from pathlib import Path

# Add src to path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from llm import OllamaClient


async def test_ollama_client():
    """Test Ollama client functionality."""
    print("\n🤖 Testing Ollama Client...")
    print("=" * 50)
    
    try:
        # Initialize client with hardcoded settings
        client = OllamaClient()
        
        # Test connection
        print("🔗 Testing connection...")
        if await client.test_connection():
            print("✅ Connection successful!")
        else:
            print("❌ Connection failed!")
            return False
        
        # Test simple completion
        print("\n📝 Testing simple completion...")
        prompt = "What is Python programming language? Answer in one sentence."
        response = await client.ask(prompt, max_tokens=50)
        print(f"Prompt: {prompt}")
        print(f"Response: {response}")
        
        # Test chat completion
        print("\n💬 Testing chat completion...")
        messages = [
            {"role": "system", "content": "You are a helpful coding assistant."},
            {"role": "user", "content": "Explain what a function is in Python."},
        ]
        response = await client.chat(messages, max_tokens=100)
        print(f"User: {messages[1]['content']}")
        print(f"Assistant: {response['content']}")
        
        # Show model info
        print(f"\n📊 Model Info: {client.get_model_info()}")
        
        return True
        
    except Exception as e:
        print(f"❌ Ollama test failed: {str(e)}")
        return False


async def test_available_models():
    """Test listing available models."""
    print("\n📋 Testing Available Models...")
    print("=" * 40)
    
    try:
        client = OllamaClient()
        models = await client.list_models()
        
        if models:
            print("✅ Available models:")
            for model in models:
                print(f"  - {model}")
        else:
            print("❌ No models found or connection failed")
            
    except Exception as e:
        print(f"❌ Error listing models: {str(e)}")


async def test_different_parameters():
    """Test different parameter settings."""
    print("\n⚙️ Testing Different Parameters...")
    print("=" * 40)
    
    try:
        # Test with different temperature settings
        temperatures = [0.1, 0.7, 1.2]
        prompt = "Write a creative story about a robot."
        
        for temp in temperatures:
            print(f"\n🌡️ Temperature: {temp}")
            # Create client with custom temperature
            client = OllamaClient()
            client.temperature = temp
            response = await client.ask(prompt, max_tokens=80)
            print(f"Response: {response[:100]}...")
            
    except Exception as e:
        print(f"❌ Parameter test failed: {str(e)}")


async def main():
    """Main demo function."""
    print("🚀 AI Learning Project - Ollama Demo")
    print("=" * 60)
    
    # Test Ollama client
    success = await test_ollama_client()
    
    if success:
        # Test available models
        await test_available_models()
        
        # Test different parameters
        await test_different_parameters()
        
        print("\n🎉 Demo completed successfully!")
        print("\n💡 What you learned:")
        print("- Ollama provides local LLM access")
        print("- No API costs or internet required")
        print("- Easy to experiment with different parameters")
        print("- Llama 2 can handle various types of questions")
        
        print("\n🚀 Next steps:")
        print("- Try the conversation test: python examples/conversation_test.py")
        print("- Experiment with different models: ollama pull <model-name>")
        print("- Modify parameters directly in the code")
    else:
        print("\n💡 Troubleshooting tips:")
        print("1. Start Ollama server: ollama serve")
        print("2. Check if llama2 is installed: ollama list")
        print("3. Install llama2: ollama pull llama2")
        print("4. Check Ollama is running: curl http://localhost:11434/api/tags")


if __name__ == "__main__":
    asyncio.run(main())