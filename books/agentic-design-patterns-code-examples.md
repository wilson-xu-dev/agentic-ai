---
title: "Agentic Design Patterns: Code Examples"
author: "Antonio Gulli"
status: in-progress
---

Companion code examples for [Agentic Design Patterns (Conceptual Notes)](./agentic-design-patterns.md).

## Part 1

### Frameworks used in this book
- LangChain: chain together language models and other components
- LangGraph: stateful extension of LangChain
- CrewAI: structured framework for orchestrating multiple AI agents, roles and tasks
- Google Agent Developer Kit (Google ADK): tools and components for building, evaluating, deploying agents

### Chapter 1: Prompt Chaining
See conceptual notes: [Chapter 1: Prompt Chaining](./agentic-design-patterns.md#chapter-1-prompt-chaining)

#### Two-Step Data Processing Pipeline (LangChain / LCEL)
The following code implements a two-step prompt chain that functions as a data processing pipeline. The initial stage is designed to parse unstructured text and extract specific information. The subsequent stage then receives this extracted output and transforms it into a structured data format.

This Python code demonstrates how to use the LangChain library to process text. It utilizes two separate prompts: one to extract technical specifications from an input string and another to format these specifications into a JSON object. The `ChatOpenAI` model is employed for language model interactions, and the `StrOutputParser` ensures the output is in a usable string format. The LangChain Expression Language (LCEL) is used to chain these prompts and the language model together. The first chain, `extraction_chain`, extracts the specifications. The `full_chain` then takes the output of the extraction and uses it as input for the transformation prompt. A sample input text describing a laptop is provided. The `full_chain` is invoked with this text, processing it through both steps, and prints the final JSON string.

```python
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Initialize the Language Model (using ChatOpenAI is recommended)
llm = ChatOpenAI(temperature=0)

# --- Prompt 1: Extract Information ---
prompt_extract = ChatPromptTemplate.from_template(
    "Extract the technical specifications from the following text:\n\n{text_input}"
)

# --- Prompt 2: Transform to JSON ---
prompt_transform = ChatPromptTemplate.from_template(
    "Transform the following specifications into a JSON object with 'cpu', 'memory', and 'storage' as keys:\n\n{specifications}"
)

# --- Build the Chain using LCEL ---
# The StrOutputParser() converts the LLM's message output to a simple string.
extraction_chain = prompt_extract | llm | StrOutputParser()

# The full chain passes the output of the extraction chain into the 'specifications'
# variable for the transformation prompt.
full_chain = (
    {"specifications": extraction_chain}
    | prompt_transform
    | llm
    | StrOutputParser()
)

# --- Run the Chain ---
input_text = "The new laptop model features a 3.5 GHz octa-core processor, 16GB of RAM, and a 1TB NVMe SSD."

# Execute the chain with the input text dictionary.
final_result = full_chain.invoke({"text_input": input_text})
print("\n--- Final JSON Output ---")
print(final_result)
```

