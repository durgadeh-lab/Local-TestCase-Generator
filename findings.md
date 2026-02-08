# Findings
## Research
- [ ] Ollama capabilities for test case generation.
- [ ] Integration points for local LLM.

## Discoveries
- **Ollama Python Library**: The official `ollama` library is the standard way to interact with Ollama locally.
- **No direct "Test Case Generator" lib**: We will need to build the generator logic ourselves using the `ollama` library to prompt the model.
- **Local Execution**: Ollama runs locally, so no external API keys are needed for the model itself, but we need to ensure the user has Ollama installed and a model pulled (e.g., `llama3`, `mistral`).

## Constraints
- Local execution only.
- Use Ollama.
- **Model**: `llama3.2` must be pulled (`ollama pull llama3.2`).
- **Dependency**: User must have Ollama installed and running.
