# Test Generation SOP

## Goal
Generate a list of structured test cases from a user-provided feature description using a local LLM.

## Inputs
- **User Description**: Raw text string describing the feature.
- **Model**: `llama3.2` (default).

## Tool Logic
1.  **Validate Input**: Ensure description is not empty.
2.  **Construct Prompt**: Inject the "Proper Template" (System Prompt).
3.  **Call Tool**: Execute `tools/generate_llm_response.py` with the prompt.
4.  **Parse Output**: Clean Markdown json blocks if present.
5.  **Return**: JSON Array of Test Cases.

## Edge Cases
- **Ollama Down**: Return error message "Ollama connection failed".
- **Invalid JSON**: Retry or return raw text with warning.
- **Empty Description**: Return error "Description required".
