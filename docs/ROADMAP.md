# Roadmap

## Near-Term

- Tool calling: parse structured tool requests and route through `ToolRegistry`.
- Memory: replace simple history buffering with a pluggable memory interface.
- Observability: request IDs, timing metrics, and structured logs.

## Longer-Term

- Multiple LLM backends (OpenAI, local GGUF, etc.) behind a common interface.
- Policy layer (tool allowlists, sandboxing, rate limits).
- API surface (FastAPI) for serving agents as a service.

