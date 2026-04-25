# Architecture

This repository is a small, modular framework for building agentic AI systems.

## Modules

- `core/`
  - `config.py`: Configuration sourced from environment variables (optionally via `.env`).
  - `logger.py`: Centralized logger setup.
  - `exceptions.py`: Framework-specific exception types.
- `llm/`
  - `engine.py`: LLM adapter (currently calls a local model via Ollama).
- `tools/`
  - `registry.py`: Tool registration and execution surface.
- `agent/`
  - `orchestrator.py`: The orchestration loop that prepares prompts and calls the LLM.

## Design Goals

- Clear separation of concerns (config, logging, orchestration, LLM, tools).
- Small interfaces that can be swapped (replace `LLMEngine`, extend `ToolRegistry`).
- Production-friendly defaults (timeouts, safe config parsing, consistent logging).
