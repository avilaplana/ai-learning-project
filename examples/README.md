# Examples

This directory contains example scripts demonstrating how to use the AI Learning Project with Ollama and Llama 2.

## Basic LLM Demo

**File**: `basic_llm_demo.py`

This script demonstrates basic usage of our Ollama client with Llama 2 running locally.

### Features:
- Tests connection to local Ollama server
- Demonstrates simple question answering with `ask()`
- Shows conversation with `chat()` method
- Tests different temperature parameters
- Lists available models
- Provides detailed error handling and logging

### Usage:

1. **Make sure Ollama is running**:
   ```bash
   ollama serve
   ```

2. **Install dependencies**:
   ```bash
   make setup
   ```

3. **Run the demo**:
   ```bash
   make basic-demo
   # or
   python examples/basic_llm_demo.py
   ```

### Expected Output:
```
🚀 AI Learning Project - Ollama Demo
============================================================

🤖 Testing Ollama Client...
==================================================
🔗 Testing connection...
✅ Connection successful!

📝 Testing simple completion...
Prompt: What is Python programming language? Answer in one sentence.
Response: Python is a high-level, interpreted programming language that is widely used for web development, scientific computing, data analysis, artificial intelligence, and more due to its simplicity, readability, and versatility.

💬 Testing chat completion...
User: Explain what a function is in Python.
Assistant: Great, I'd be happy to help! In Python, a function is a block of code that can be called multiple times from different parts of a program...

📊 Model Info: {'model': 'llama2', 'provider': 'ollama', 'base_url': 'http://localhost:11434', 'max_tokens': 1000, 'temperature': 0.7, 'top_p': 0.9, 'top_k': 40, 'repeat_penalty': 1.1}

📋 Testing Available Models...
========================================
✅ Available models:
  - llama2:latest

⚙️ Testing Different Parameters...
========================================

🌡️ Temperature: 0.1
Response: In the year 2154, the city of New Tokyo was bustling with activity...

🌡️ Temperature: 0.7
Response: In a world not so different from our own, robots had become an integral part of society...

🌡️ Temperature: 1.2
Response: In the year 2154, the city of New Tokyo was bustling with activity...

🎉 Demo completed successfully!
```

## Conversation Test

**File**: `conversation_test.py`

This script demonstrates a 3-question conversation to show how the LLM maintains context across multiple exchanges.

### Features:
- Tests conversation context preservation
- Shows how the LLM "remembers" previous questions
- Demonstrates both `ask()` and `chat()` methods
- Tests simple Q&A functionality

### Usage:

```bash
make conversation-demo
# or
python examples/conversation_test.py
```

### Expected Output:
```
🚀 Ollama + Llama 2 Test Suite
============================================================
🤖 Llama 2 Conversation Test
==================================================

🔗 Testing connection to Ollama...
✅ Connection successful!

💬 Starting conversation with Llama 2...
--------------------------------------------------

👤 User: What is Python programming language?
🤖 Assistant: Python is a high-level, interpreted programming language that is widely used for various purposes such as web development, scientific computing, data analysis, artificial intelligence, and more...

👤 User: Can you give me a simple Python example?
🤖 Assistant: Of course! Here is a simple Python program that prints "Hello, World!" to the screen:
```
print("Hello, World!")
```

👤 User: What was our first question about?
🤖 Assistant: Our first question was "What is Python programming language?"

📊 Conversation Summary
------------------------------
Total messages: 6
Model used: llama2
Total tokens used: 876
```

## Next Steps

After running the demos successfully, you can:

1. **Experiment with different prompts** - Modify the demo scripts to test different types of questions
2. **Try different models** - Use `ollama pull <model-name>` to download other models
3. **Adjust parameters** - Experiment with temperature, max_tokens, and other parameters
4. **Build your own examples** - Create new scripts using the OllamaClient

## Troubleshooting

### Common Issues:

1. **Ollama Not Running**: Make sure Ollama server is running with `ollama serve`
2. **Model Not Found**: Ensure Llama 2 is installed with `ollama pull llama2`
3. **Connection Refused**: Check that Ollama is running on `http://localhost:11434`
4. **Import Errors**: Ensure you're running from the project root directory

### Getting Help:

- Check the main README.md for setup instructions
- Review the PROJECT_JOURNAL.md for learning notes
- Visit [Ollama Documentation](https://ollama.ai/docs) for more information
