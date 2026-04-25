from llm.engine import LLMEngine
from agent.orchestrator import Orchestrator
from tools.registry import ToolRegistry
from dotenv import load_dotenv

# Setup
load_dotenv()
llm = LLMEngine()
tools = ToolRegistry()

agent = Orchestrator(llm, tools)

# Run loop
while True:
    try:
        user_input = input("You: ").strip()
    except (KeyboardInterrupt, EOFError):
        print()
        break

    if user_input.casefold() in {"exit", "quit", "q"}:
        break
    if not user_input:
        continue

    response = agent.run(user_input)
    print("AI:", response)
