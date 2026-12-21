"""Chapter 1: Prompt Chaining — Two-Step Data Processing Pipeline (LangChain / LCEL).

Demonstrates chaining two focused prompts with LangChain Expression Language (LCEL):
1. Extract technical specifications from unstructured text.
2. Transform the extracted specifications into a structured JSON object.

Run:
    uv run examples/01_prompt_chaining/langchain_lcel.py
"""

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


def build_chain():
    # Initialize the Language Model (uses OPENAI_API_KEY from environment / .env)
    llm = ChatOpenAI(temperature=0)

    # --- Prompt 1: Extract Information ---
    prompt_extract = ChatPromptTemplate.from_template(
        "Extract the technical specifications from the following text:\n\n{text_input}"
    )

    # --- Prompt 2: Transform to JSON ---
    prompt_transform = ChatPromptTemplate.from_template(
        "Transform the following specifications into a JSON object with "
        "'cpu', 'memory', and 'storage' as keys:\n\n{specifications}"
    )

    # --- Build the Chain using LCEL ---
    # StrOutputParser converts the LLM's message output into a plain string.
    extraction_chain = prompt_extract | llm | StrOutputParser()

    # Pass the output of extraction_chain into the 'specifications' variable
    # of prompt_transform.
    full_chain = (
        {"specifications": extraction_chain}
        | prompt_transform
        | llm
        | StrOutputParser()
    )
    return full_chain


def main() -> None:
    load_dotenv()

    chain = build_chain()
    input_text = (
        "The new laptop model features a 3.5 GHz octa-core processor, "
        "16GB of RAM, and a 1TB NVMe SSD."
    )

    final_result = chain.invoke({"text_input": input_text})
    print("\n--- Final JSON Output ---")
    print(final_result)


if __name__ == "__main__":
    main()

