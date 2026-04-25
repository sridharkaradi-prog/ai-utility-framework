# AI Utility Framework

## Overview

A modular AI framework designed to build Agentic AI systems with:

* Config-driven architecture
* Centralized logging
* Structured error handling
* Extensible orchestration layer

---

## Architecture

User -> Orchestrator -> LLM -> Tools -> Response

---

## Features

* Pluggable LLM (local via Ollama)
* Tool registry system
* Central config management
* Structured logging
* Custom exception handling

---

## Project Structure

core/ -> config, logging, exceptions
llm/ -> LLM abstraction
agent/ -> orchestration logic
tools/ -> tool registry
tests/ -> unit tests

---

## Quickstart

1. Install dependencies:

   `pip install -r requirements.txt`

2. Install Ollama and ensure `ollama` is on your PATH.
3. (Optional) Create a `.env` from `.env.example` and set `MODEL_NAME`.
3. Pull a model (example):

   `ollama pull llama3`
4. Run:

   `python main.py`

---

## Why this project?

This framework is designed to:

* Separate concerns (LLM, tools, orchestration)
* Enable scalability
* Provide production-ready foundations for AI systems

---

## Next Steps

* Add memory module
* Add tool calling logic
* Add API integration
