# Task Plan
## Phases
1. Initialization
2. Blueprinting
3. Architecture Setup
4. Implementation
5. Testing & Validation

## Goals
- Create a local LLM Testcase Generator using Ollama.
- Ensure deterministic and self-healing automation.

## Checklists
### Phase 1: Blueprint
- [x] **Discovery**: Answer 5 core questions (North Star, Integrations, Source of Truth, Delivery Payload, Behavioral Rules).
- [x] **Research**: Investigate Ollama API and patterns.
- [x] **Data Schema**: Defined in `gemini.md`.
- [ ] **Approve Blueprint**: User sign-off on the UI choice and Prompt Template.

### Phase 2: Architecture
- [x] **Link**: Verify Ollama connection (Verified via PowerShell).
- [x] **Link**: Pull `llama3.2` model (Done).
- [ ] **Define Layers**: A.N.T. layers (UI -> Controller -> Ollama Service).

### Phase 3: Implementation
- [x] **Setup**: Project scaffolding and `requirements.txt`.
- [x] **Nexus**: Create `OllamaClient` wrapper (`generator.py`).
- [x] **Nexus**: Implement the "Proper Template" prompt strategy.
- [x] **Adapter**: Build Chat UI (`app.py` - DEPRECATED).
- [x] **Adapter**: Build Flask API (`backend.py` running on **port 5000** - `http://localhost:5000`).
- [x] **Adapter**: Build HTML/JS Frontend (`index.html` running on **port 8080** - `http://localhost:8080`).
- [ ] **Validation**: Test with sample inputs.

- [ ] Answer Discovery Questions
- [ ] Define Data Schema in gemini.md
- [ ] Approve Blueprint
