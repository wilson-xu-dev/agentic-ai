# agentic-ai

Personal repository for documenting Agentic AI concepts, design patterns, frameworks, and runnable code examples.

## Repository Structure

```text
agentic-ai/
├── notes/                      # Centralized knowledge base (concepts & frameworks)
│   ├── design-patterns.md      # Core Agentic AI concepts, patterns, and use cases
│   ├── langchain.md            # LangChain notes & API cheat sheet
│   └── langgraph.md            # LangGraph notes
├── examples/                   # Runnable Python examples
│   ├── 01_prompt_chaining/
│   │   └── langchain_lcel.py
│   └── 1.5_personal_chef.py
├── pyproject.toml              # Python dependencies managed with uv
└── .env.example                # Environment variable template
```

## Knowledge Base
- **[Agentic Design Patterns](./notes/design-patterns.md):** Core concepts, agent complexity levels, context engineering, and design patterns
- **[LangChain](./notes/langchain.md):** Chain together language models, prompts, tools, memory, and agents
- **[LangGraph](./notes/langgraph.md):** Stateful graph-based extension of LangChain
- **CrewAI:** Structured framework for orchestrating multiple AI agents, roles, and tasks *(planned)*
- **Google Agent Developer Kit (Google ADK):** Tools and components for building, evaluating, and deploying agents *(planned)*

## Getting Started (with `uv`)

1. **Install dependencies:**
   ```bash
   uv sync
   ```

2. **Configure API keys:**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and fill in your `OPENAI_API_KEY` (and any other provider keys you add later).

3. **Run a Python example:**
   ```bash
   uv run examples/01_prompt_chaining/langchain_lcel.py
   ```

4. **Launch JupyterLab for notebooks:**
   ```bash
   uv run jupyter lab
   ```
   *(If opening `.ipynb` files directly in your IDE, select the `.venv` Python interpreter as the kernel.)*

5. **Add new packages as you explore frameworks:**
   ```bash
   uv add crewai google-adk
   ```
