# Project Constitution (gemini.md)

## Data Schemas

### Core Entities

#### TestCase
- **id**: string (UUID or sequential)
- **title**: string
- **description**: string
- **preconditions**: string (optional)
- **steps**: list[string]
- **expected_result**: string
- **priority**: string (Low, Medium, High)

#### ChatPayload
- **user_input**: string (The feature or scenario to test)
- **system_prompt**: string (The "Proper Template" stored in code)
- **generated_test_cases**: list[TestCase]

## Behavioral Rules
- **Model**: strictly use `llama3.2` via Ollama.
- **Input**: User provides raw text description of a feature.
- **Output**: System generates structured test cases in the Chat UI.
- **Reliability**: If Ollama fails, retry or safeguard the UI state.
- **Template**: Use the hardcoded "Proper Template" for all generations.

## Architectural Invariants
- **A.N.T. 3-layer architecture**:
    - **Adapter (UI)**: Chat Interface (Streamlit/Web).
    - **Nexus (Logic)**: Prompt Engineering & Ollama Client.
    - **Tool (Data)**: Local Model Interaction.
- **Local-First**: No external API calls dependent on internet (except initial model pull).
