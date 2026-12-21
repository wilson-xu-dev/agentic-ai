---
title: "Introduction to LangChain - Python"
category: framework
status: in-progress
docs: "https://academy.langchain.com/courses/foundation-introduction-to-langchain-python"
github: "https://github.com/langchain-ai/lca-lc-foundations/tree/main"
---

## Overview
Notes on LangChain — a framework for chaining language models, prompts, tools, retrieval, and other components into LLM-powered applications.

## Module 1: Create Agent

### Quick Reference

| Need | LangChain API | Key Detail / Return |
| --- | --- | --- |
| Init model | `init_chat_model("model", **kwargs)` | Provider-agnostic (`langchain.chat_models`); `.text`, `.response_metadata` |
| Create agent | `create_agent(model, system_prompt, tools, response_format, checkpointer)` | Accepts model string or instance; returns `{"messages": [...]}` |
| Stream output | `agent.stream(..., stream_mode="messages")` | Yields `(token, metadata)` to reduce perceived latency |
| Structured output | `response_format=MyBaseModel` | Parsed Pydantic object in `response["structured_response"]` |
| Define tool | `@tool` / `@tool("name", description="...")` | LLM relies on name + docstring + type hints |
| Short-term memory | `checkpointer=InMemorySaver()` | Pass `config={"configurable": {"thread_id": "1"}}` per conversation |
| Multimodal input | `HumanMessage(content=[{"type": "image"\|"audio", "base64": ..., "mime_type": ...}])` | List of content blocks instead of a plain string |

---

### Lesson 1: Foundational Models & Prompting

#### Initialising & Invoking a Model
- Use `init_chat_model` for a provider-agnostic interface, or import a provider class directly (`ChatOpenAI`, `ChatAnthropic`, `ChatGoogleGenerativeAI`). See [Chat Model Integrations](https://docs.langchain.com/oss/python/integrations/chat).
- Common optional kwargs: `use_responses_api`, `temperature` (randomness), `max_tokens`, `timeout`, `max_retries`.

```python
from langchain.chat_models import init_chat_model

model = init_chat_model(
    model="gpt-6-luna",
    use_responses_api=True,
    temperature=1.0,
    max_tokens=20000,
    timeout=60.0,
    max_retries=5,
)
response = model.invoke("Hello, how are you?")
print(response.text)               # plain text answer
print(response.response_metadata)  # token usage, model name, finish reason, etc.
```

#### Creating & Invoking an Agent (Base Pattern)
- `create_agent` accepts either a model instance or a model name string (e.g. `create_agent("gpt-6-luna")`).
- Invoke with a dict of `{"messages": [...]}`. To pass multi-turn history manually (without a checkpointer), include alternating `HumanMessage` / `AIMessage` entries.
- Prefer `response["messages"][-1].text` over `.content` when using OpenAI's Responses API (where `.content` may be a list of reasoning + text blocks).

```python
from langchain.agents import create_agent
from langchain.messages import AIMessage, HumanMessage

agent = create_agent(model="gpt-6-luna")

# Single turn
response = agent.invoke({"messages": [HumanMessage(content="What's the capital of the Moon?")]})
print(response["messages"][-1].text)

# Manual multi-turn history
response = agent.invoke({
    "messages": [
        HumanMessage(content="What's the capital of the Moon?"),
        AIMessage(content="The capital of the Moon is Luna City."),
        HumanMessage(content="Tell me more about it."),
    ]
})
```

#### Streaming Output
Agents can take seconds to minutes; stream tokens with `stream_mode="messages"` to reduce perceived latency:

```python
for token, metadata in agent.stream(
    {"messages": [HumanMessage(content="Tell me about Luna City")]},
    stream_mode="messages",
):
    if token.content:
        print(token.content, end="", flush=True)
```

#### Prompting Patterns (`system_prompt`)
Pass `system_prompt` to `create_agent(model=..., system_prompt=...)` to steer persona, examples, or text layout:
- **Role / Persona:** `"You are a science fiction writer, create a capital city at the user's request."`
- **Structured prompt:** Spell out explicit fields (e.g. `Name:`, `Location:`, `Vibe:`, `Economy:`) in `system_prompt` when free-form text with headings is enough.
- **Few-shot examples:** Provide input–output pairs in `system_prompt` to lock in style, tone, or edge-case behavior:

```python
system_prompt = """
You are a science fiction writer, create a space capital city at the user's request.

User: What is the capital of Mars?
Scifi Writer: Marsialis

User: What is the capital of Venus?
Scifi Writer: Venusovia
"""
```

#### Structured Output (`response_format`)
For typed, machine-readable output, pass a Pydantic `BaseModel` via `response_format` instead of describing the format in prose; read the parsed object from `response["structured_response"]`:

```python
from pydantic import BaseModel

class CapitalInfo(BaseModel):
    name: str
    location: str
    vibe: str
    economy: str

scifi_agent = create_agent(
    model="gpt-6-luna",
    system_prompt="You are a science fiction writer, create a capital city at the user's request.",
    response_format=CapitalInfo,
)

response = scifi_agent.invoke({"messages": [HumanMessage(content="What is the capital of The Moon?")]})
capital_info = response["structured_response"]  # CapitalInfo instance
print(capital_info.name, capital_info.location)
```

**When to use Few-Shot vs. Structured Output:**
- **Structured Output (`response_format`)** controls **shape & types** — use it whenever downstream code (APIs, UI cards, DB writes, prompt chains) needs guaranteed, parseable fields.
- **Few-Shot Examples (`system_prompt`)** control **style, tone, & judgment** — use them to steer phrasing, brevity, domain conventions, or edge cases that a schema alone can't capture.
- **Combine both** when you need strict schema validation *and* consistent quality/style inside those fields.

---

### Lesson 2: Tools
- Tools separate an **agent** from a passive chatbot by letting it take actions, observe results, and react.
- **Tool-calling message lifecycle:**
  ```text
  HumanMessage -> AIMessage (tool_calls) -> ToolMessage (tool output) -> AIMessage (final answer)
  ```
- The LLM decides when and how to call a tool using its **name**, **docstring/description**, and **type hints**.

#### Defining & Testing Tools
```python
from langchain.tools import tool

# Default: uses function name + docstring
@tool
def square_root(x: float) -> float:
    """Calculate the square root of a number"""
    return x ** 0.5

# Custom name and/or description override
@tool("square_root", description="Calculate the square root of a number")
def tool1(x: float) -> float:
    return x ** 0.5

# Test a tool directly without an LLM
square_root.invoke({"x": 467})
```

#### Binding Tools to an Agent (e.g. Web Search with Tavily)
```python
from typing import Any, Dict
from tavily import TavilyClient

tavily_client = TavilyClient()

@tool
def web_search(query: str) -> Dict[str, Any]:
    """Search the web for information"""
    return tavily_client.search(query)

agent = create_agent(model="gpt-6-luna", tools=[web_search])
response = agent.invoke({"messages": [HumanMessage(content="Who is the current mayor of San Francisco?")]})

# Inspect tool calls made by the model
print(response["messages"][1].tool_calls)
```

> Note: The tutorial introduces LangSmith here for tracing and debugging agent steps (skipped for now).

---

### Lesson 3: Short-Term Memory
- Without a checkpointer, every `agent.invoke()` call is stateless.
- Attach `InMemorySaver()` as `checkpointer` and pass a `thread_id` in `config` so invocations sharing the same `thread_id` retain conversation history.
- By default, agent state tracks `messages` only; custom fields (e.g. `user_id`, `language`) can be added in later modules.

```python
from langgraph.checkpoint.memory import InMemorySaver

agent = create_agent("gpt-6-luna", checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "1"}}

agent.invoke({"messages": [HumanMessage(content="My favourite colour is green.")]}, config)
response = agent.invoke({"messages": [HumanMessage(content="What's my favourite colour?")]}, config)
print(response["messages"][-1].text)
```

---

### Lesson 4: Multimodal Messages
- Pass a **list of content blocks** to `HumanMessage(content=[...])` instead of a plain string.
- Base64-encode raw file bytes (`base64.b64encode(data).decode("utf-8")`) and specify the matching `mime_type`.
- Make sure the chosen model supports the modality (e.g. `gpt-audio` for audio inputs).

```python
# Image input
image_msg = HumanMessage(content=[
    {"type": "text", "text": "Tell me about this capital"},
    {"type": "image", "base64": img_b64, "mime_type": "image/png"},
])
agent.invoke({"messages": [image_msg]})

# Audio input (requires an audio-capable model)
audio_agent = create_agent(model="gpt-audio")
audio_msg = HumanMessage(content=[
    {"type": "text", "text": "Tell me about this audio file"},
    {"type": "audio", "base64": aud_b64, "mime_type": "audio/wav"},
])
audio_agent.invoke({"messages": [audio_msg]})
```

---

### Lesson 5: Personal Chef (Module 1 Capstone)
Combines all Module 1 primitives into one complete runnable agent: **model** + **system prompt** + **tool (`web_search`)** + **short-term memory (`InMemorySaver`)** + **multimodal image input**.

```python
import base64
import mimetypes
from pathlib import Path
from typing import Any, Dict

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from tavily import TavilyClient

load_dotenv()

tavily_client = TavilyClient()


@tool
def web_search(query: str) -> Dict[str, Any]:
    """Search the web for information"""
    return tavily_client.search(query)


def encode_image(image_path: str) -> tuple[str, str]:
    """Read a local image and return (base64_str, mime_type)."""
    path = Path(image_path)
    mime_type, _ = mimetypes.guess_type(path)
    img_b64 = base64.b64encode(path.read_bytes()).decode("utf-8")
    return img_b64, mime_type or "image/png"


system_prompt = """
You are a personal chef. The user will give you a list or photo of ingredients they have left over in their house.

Using the web search tool, search the web for recipes that can be made with the ingredients they have.

Return recipe suggestions and eventually the recipe instructions to the user, if requested.
"""

agent = create_agent(
    model="gpt-6-luna",
    tools=[web_search],
    system_prompt=system_prompt,
    checkpointer=InMemorySaver(),
)

config = {"configurable": {"thread_id": "1"}}

# Turn 1: Multimodal input (text + image of leftover ingredients)
img_b64, mime_type = encode_image("fridge.jpg")
response = agent.invoke(
    {
        "messages": [
            HumanMessage(
                content=[
                    {"type": "text", "text": "Here are my leftover ingredients. What can I make?"},
                    {"type": "image", "base64": img_b64, "mime_type": mime_type},
                ]
            )
        ]
    },
    config,
)
print(response["messages"][-1].text)

# Turn 2: Follow-up using short-term memory (same thread_id)
followup = agent.invoke(
    {"messages": [HumanMessage(content="Give me the step-by-step recipe for the first option.")]},
    config,
)
print(followup["messages"][-1].text)
```

> In a Jupyter notebook, you can swap `encode_image(...)` for `ipywidgets.FileUpload` to upload an image interactively.

## Module 2: Advanced Agent
### Model Context Protocol (MCP)
### Context and State
### Multi-Agent Systems
### Project: Wedding Planner

## Module 3: Production-Ready Agent
### What is Middleware?
### Managing Long Conversations
### Human In The Loop (HITL)
### Dynamic Agents
### Project: Email Assistant
### Bonus: Agent Chat UI
