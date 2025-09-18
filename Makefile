# AI Learning Project - Simple Makefile

.PHONY: help setup basic_demo conversation_demo clean clean-venv

help: ## Show available commands
	@echo "Available commands:"
	@echo "  make setup           - Create virtual environment and install dependencies"
	@echo "  make basic-demo      - Run the basic LLM demo"
	@echo "  make conversation-demo - Run the conversation test with 3 questions"
	@echo "  make clean           - Clean up generated files"
	@echo "  make clean-venv      - Remove virtual environment"

setup: ## Set up the project
	@echo "Setting up project..."
	@python -m venv venv
	@source venv/bin/activate && pip install -r requirements.txt
	@echo "✅ Setup complete! Run 'make basic_demo' or 'make conversation_demo' to test"

basic-demo: ## Run the basic LLM demo
	@source venv/bin/activate && python examples/basic_llm_demo.py

conversation-demo: ## Run the conversation test with 3 questions
	@source venv/bin/activate && python examples/conversation_test.py

clean: ## Clean up generated files
	@rm -rf __pycache__/ src/__pycache__/ examples/__pycache__/

clean-venv: ## Remove virtual environment
	@deactivate 2>/dev/null || true
	@rm -rf venv/
	@echo "✅ Virtual environment removed"