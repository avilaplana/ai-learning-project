"""
Conversation Test with Llama 2

This script demonstrates a conversation with 3 questions using Ollama and Llama 2.
It shows how the LLM maintains context across multiple exchanges.
"""

import asyncio
import sys
from pathlib import Path

# Add src to path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from llm import OllamaClient


async def conversation_test():
    """Test a conversation with 3 questions using Llama 2."""
    print("🤖 Llama 2 Conversation Test")
    print("=" * 50)
    
    try:
        # Initialize Ollama client with hardcoded settings
        client = OllamaClient()
        
        # Test connection
        print("\n🔗 Testing connection to Ollama...")
        if await client.test_connection():
            print("✅ Connection successful!")
        else:
            print("❌ Connection failed!")
            return False
        
        # Start conversation
        print("\n💬 Starting conversation with Llama 2...")
        print("-" * 50)
        
        # Initialize conversation with system message
        messages = [
            {
                "role": "system", 
                "content": "You are a helpful AI assistant. Answer questions clearly and concisely."
            }
        ]
        
        # Question 1: About Python
        print("\n👤 User: What is Python programming language?")
        messages.append({"role": "user", "content": "What is Python programming language?"})
        
        response1 = await client.chat(messages, max_tokens=150)
        print(f"🤖 Assistant: {response1['content']}")
        messages.append({"role": "assistant", "content": response1['content']})
        
        # Question 2: Follow-up about Python
        print("\n👤 User: Can you give me a simple Python example?")
        messages.append({"role": "user", "content": "Can you give me a simple Python example?"})
        
        response2 = await client.chat(messages, max_tokens=200)
        print(f"🤖 Assistant: {response2['content']}")
        messages.append({"role": "assistant", "content": response2['content']})
        
        # Question 3: About the conversation
        print("\n👤 User: What was our first question about?")
        messages.append({"role": "user", "content": "What was our first question about?"})
        
        response3 = await client.chat(messages, max_tokens=100)
        print(f"🤖 Assistant: {response3['content']}")
        
        # Show conversation summary
        print("\n📊 Conversation Summary")
        print("-" * 30)
        print(f"Total messages: {len(messages)}")
        print(f"Model used: {response1['model']}")
        print(f"Total tokens used: {response1['usage']['total_tokens'] + response2['usage']['total_tokens'] + response3['usage']['total_tokens']}")
        
        # Show model info
        print(f"\n📋 Model Info: {client.get_model_info()}")
        
        return True
        
    except Exception as e:
        print(f"❌ Conversation test failed: {str(e)}")
        return False


async def simple_questions_test():
    """Test with simple individual questions (no conversation context)."""
    print("\n🔍 Simple Questions Test")
    print("=" * 30)
    
    client = OllamaClient()
    
    questions = [
        "What is 2 + 2?",
        "What is the capital of France?",
        "What is machine learning?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n❓ Question {i}: {question}")
        try:
            response = await client.ask(question, max_tokens=100)
            print(f"✅ Answer: {response}")
        except Exception as e:
            print(f"❌ Error: {str(e)}")


async def main():
    """Main test function."""
    print("🚀 Ollama + Llama 2 Test Suite")
    print("=" * 60)
    
    # Test 1: Conversation with context
    success = await conversation_test()
    
    if success:
        # Test 2: Simple questions
        await simple_questions_test()
        
        print("\n🎉 All tests completed successfully!")
        print("\n💡 Key observations:")
        print("- Llama 2 maintains conversation context")
        print("- Responses are generated locally (no API costs)")
        print("- Model can answer follow-up questions")
        print("- Simple questions work well for quick answers")
    else:
        print("\n💡 Troubleshooting tips:")
        print("1. Make sure Ollama is running: ollama serve")
        print("2. Check if llama2 model is installed: ollama list")
        print("3. Install llama2 if needed: ollama pull llama2")


if __name__ == "__main__":
    asyncio.run(main())
