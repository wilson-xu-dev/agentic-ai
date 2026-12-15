---
title: "Agentic Design Patterns: A Hands-On Guide to Building Intelligent Systems"
author: "Antonio Gulli"
status: in-progress
---

> Companion code examples: [Agentic Design Patterns — Code Examples](./agentic-design-patterns-code-examples.md)

## Core Thesis
We are moving beyond building models that can simply process information to creating intelligent systems that can reason, plan, and act to achieve complex goals with ambiguous tasks.

An AI agent, powered by a reasoning model, has the potential to observe, adapt, and find another way while navigating countless edge cases of reality. 

It represents a shift from simply telling a computer what to do, to explaining why we need something done and trusting it to figure out the how.

Large language models, the cognitive engines of these agents, must be harnessed with structure and thoughtful design. The agentic patterns in this book will be foundational for building robust, scalable, and reliable intelligent systems.

## Part 0
### What are Agentic Systems
An Agentic System
- is given pre-defined goals
- perceives its environment and gathers necessary information
- devises a plan of action by considering the optimal approach to achieve the goal
- executes the plans
- observes successful outcomes and adapts accordingly

It could:
- perceive nuances of a user's query and ask clarifying questions
- access knowledge bases and interact with other internal systems
- resolve issues and anticipate future needs

Unlike traditional software, which follows rigid, step-by-step insturctions, agents exhibit a degree of flexibility and intitiative. 

### Why Patterns Matter in Agent Development
Agentic design patterns are templates of proven approaches to building more robust and reliable systems, while addressing design and implementation challenges in the agentic domain.

They help avoid reinventing fundamental solutions like:
- Managing conversational flow
- Integrating external capabilities
- Coordinating multiple agent actions

### Transitioning from LLM Workflows to RAG, AI Agents, and Agentic AI
- **LLM Workflow** (basic prompts & rule-based automation):
  A user prompt kicks off a predefined, rule-based trigger that passes the request to an LLM, which draws on connected tools and data sources to generate an output.
```text
User -> Prompt -> Rules based Trigger -> LLM (Tools, Data Sources) -> Output
```
- **RAG** (grounding models on factual data):
  A user prompt queries external data sources that are embedded and stored in a vector database (Retrieval), then combines the retrieved data with tools (Augmented) to produce a factually grounded output.
```text
User -> Prompt -> RAG [Retrieval (Data Sources <-> Embedding -> Vector DB) -> Augmented (Data <-> Tools)] -> Output
```
- **AI Agent** (individual autonomous agent using tools):
  A user prompt goes directly to a single autonomous LLM that can plan, reason, hold conversations, retain memory, query databases, and invoke tools iteratively to arrive at an output.
```text
User -> Prompt -> AI Agent [LLM <-> (Chat, Database, Planning, Memory, Tools, Reasoning)] -> Output
```
- **Agentic AI** (team of specialized collaborating agents):
  A user prompt is tackled by multiple specialized agents working together—for example, Agent 1 handles memory, reasoning, and chat while collaborating back and forth with Agent 2, which manages tools, databases, and human-in-the-loop checkpoints before producing the final output.
```text
User -> Prompt -> Agent 1 (Memory, Reasoning, Chat) <-> Agent 2 (Tools, Database, Human in the Loop) -> Output
```

### Different levels of Agent Complexity
#### Level 0: The Core Reasoning Engine
- the LLM operates without tools, memory or environment interaction
- it responds solely based on its pretrained knowledge, and has no awareness of current events

#### Level 1: The Connected Problem-Solver
- the LLM becomes a functional agent by connecting to and utilizing external tools
- it can execute a sequence of actions to gather and process information from external sources (e.g. internet, database)

#### Level 2: The Strategic Problem-Solver
- an agent can perform strategic planning, proactive assistance, and self-improvement
- prompt engineering and context engineering as core skills
- agent moves beyond single-tool use to tackle complex, multi-part problems
- while executing a sequence of actions, it actively performs context engineering, i.e. strategically select, package and manage the most relevant information for each step
- agent achieves self-improvement by refining its own context engineering processes

#### Level 3: The Collaborative Multi-Agent Systems
- moving away from single, all-powerful super-agent towards sophisticated, collaborative multi-agent systems. 
- complex challenges are solved by a team of specialists working in concert, rather than a single generalist
- an orchestrator agent that delegates tasks to other specialized agents and seamlessly communicates with them to align and achieve the collective goal. 
- Each specialist agent can 

### Context Engineering
Context Engineering is the systematic discipline of designing, constructing,
and delivering a complete informational environment to an AI model prior to token
generation.
- The quality of a model's output depends more on the richness of the context provided than the model's architecture itself. In contrast to traditional prompt engineering which focuses primarily on optimizing the phrasing of a user's immediate query.

The context comes from multiple sources:
- System prompt that defines the AI's operational parameters
- Data from knowledge bases
- Real-time data from external API
- Implicit data such as user identity, interaction history, environmental state etc.

The task is reframed from merely answering a question to building a comprehensive operational picture for the agent.
- This allows the model
to generate outputs that are highly relevant, personalized, and pragmatically useful. 

The "engineering" component involves creating robust pipelines to fetch and transform data at runtime and establishing feedback loops to continually improve context quality.
- Tools like Google's Vertex AI prompt
optimizer can enhance model performance by systematically evaluating responses
against a set of sample inputs and predefined evaluation metrics. 

## Part 1
### Chapter 1: Prompt Chaining
Complex tasks often overwhelm LLMs when handled within a single prompt, leading to unreliable and inaccurate outputs. 
- The cognitive load on the model increases the likelihood of errors such as overlooking instructions, losing context, error propagation and generating incorrect information.
- A monolithic prompt struggles to manage multiple constraints and sequential reasoning steps effectively.

Prompt chaining provides a standardized solution by breaking down a complex
problem into a sequence of smaller, interconnected sub-tasks. Each step in the chain
uses a focused prompt to perform a specific operation, significantly improving reliability and control. 
- The output from one prompt is passed as the input to the next, creating a logical workflow that progressively builds towards the final solution.
- This modular, divide-and-conquer strategy makes the process more manageable, easier to debug, and allows for the integration of external tools or structured data formats between steps.

This pattern is used when a task is 
- too complex for a single prompt
- involves multiple distinct processing stages
- requires interaction with external tools between steps
- when building Agentic systems that need to perform multi-step reasoning and maintain state.

#### Role of Structured Output
- The reliability of a prompt chain is highly dependent on the integrity of the data passed between steps.
- If the output of one prompt is ambiguous or poorly formatted, the subsequent prompt may fail due to faulty input.
- To mitigate this, specifying a structured output format, such as JSON or XML, is crucial.
- For example, the output from the trend identification step could be formatted as a JSON object.

#### Example: Analyze a market research report
- Requirements: analyse report, summmarize findings, identify trends with data points, draft email
```text
initial prompt (summarisation):
"Summarize the key findings of the following market research report: [text]."

second prompt (trend identification):
"Using the summary, identify the top three emerging trends and extract the specific data points that support each trend: [output from step 1]."

third prompt (email composition):
"Draft a concise email to the marketing team that
outlines the following trends and their supporting data: [output from step 2]."
```

#### Use Case 1: Information Processing Workflows
Processing raw information through multiple transformations. Examples:
- Automated content analysis
- AI-driven research assistants
- Complex report generation

A prompt chain could look like:
```text
    Prompt 1: Extract text content from a given URL or document.

    Prompt 2: Summarize the cleaned text.

    Prompt 3: Extract specific entities (e.g., names, dates, locations) from the summary or original text.

    Prompt 4: Use the entities to search an internal knowledge base.

    Prompt 5: Generate a final report incorporating the summary, entities, and search results.
```

#### Use Case 2: Complex Query Answering
Answering complex questions that require multiple steps of reasoning or information retrieval. Such systems are required when a query cannot be answered from a single data point but instead necessitates a series of logical steps or the integration of information from diverse sources.

Example: "What were the main causes of the stock market crash in 1929, and how did government policy respond?"

```text
    Prompt 1: Identify the core sub-questions in the user's query (causes of crash,
    government response).

    Prompt 2: Research or retrieve information specifically about the causes of the 1929 crash.
    
    Prompt 3: Research or retrieve information specifically about the government's policy response to the 1929 stock market crash.

    Prompt 4: Synthesize the information from steps 2 and 3 into a coherent answer to the original query.
```

Note: Complex operations frequently combine parallel processing for independent data gathering with prompt chaining for the dependent steps of synthesis and refinement.

#### Use Case 3: Data Extraction and Transformation
The conversion of unstructured text into a structured format is typically achieved through an iterative process, requiring sequential modifications to improve the accuracy and completeness of the output.

Example: Data extraction and analysis from unstructured sources like forms, invoices, or emails. 

```text
    Prompt 1: Attempt to extract specific fields (e.g., name, address, amount) from an
    invoice document.

    Processing: Check if all required fields were extracted and if they meet format
    requirements.

    Prompt 2 (Conditional): If fields are missing or malformed, craft a new prompt asking the
    model to specifically find the missing/malformed information, perhaps providing context
    from the failed attempt.

    Processing: Validate the results again. Repeat if necessary.

    Output: Provide the extracted, validated structured data.
```

1. Initially, a large language model is employed to perform the primary text extraction from the document image. 
2. Following this, the model processes the raw output to normalize the data, a
step where it might convert numeric text, such as "one thousand and fifty," into its numerical equivalent, 1050. 
3. A significant challenge for LLMs is performing precise mathematical
calculations. Therefore, in a subsequent step, the system can delegate any required arithmetic operations to an external calculator tool. 
- The LLM identifies the necessary calculation, feeds the normalized numbers to the tool, and then incorporates the precise result. 
- This chained sequence of text extraction, data normalization, and external tool use achieves a final, accurate result that is often difficult to obtain reliably from a single LLM query.

#### Use Case 4: Content Generation
The composition of complex content is a procedural task that is typically decomposed into distinct phases, including initial ideation, structural outlining, drafting, and subsequent revision

```text
    Prompt 1: Generate 5 topic ideas based on a user's general interest.

    Processing: Allow the user to select one idea or automatically choose the best one.

    Prompt 2: Based on the selected topic, generate a detailed outline.

    Prompt 3: Write a draft section based on the first point in the outline.

    Prompt 4: Write a draft section based on the second point in the outline, providing the
    previous section for context. Continue this for all outline points.

    Prompt 5: Review and refine the complete draft for coherence, tone, and grammar.
```

#### Use Case 5: Conversational Agents with State
Although comprehensive state management architectures employ methods more complex than sequential linking, prompt chaining provides a foundational mechanism for preserving conversational continuity.

This technique maintains context by constructing each conversational turn as a new prompt that systematically incorporates information or extracted entities from preceding interactions in the dialogue sequence.

```text
    Prompt 1: Process User Utterance 1, identify intent and key entities.

    Processing: Update conversation state with intent and entities.

    Prompt 2: Based on current state, generate a response and/or identify the next required
    piece of information.

    Repeat for subsequent turns, with each new user utterance initiating a chain that leverages the accumulating conversation history (state).
```

#### Use Case 6: Code Generation and Refinement
The generation of functional code is typically a multi-stage process, requiring a problem to be decomposed into a sequence of discrete logical operations that are executed progressively.

```text
    Prompt 1: Understand the user's request for a code function. Generate pseudocode or an outline.

    Prompt 2: Write the initial code draft based on the outline.

    Prompt 3: Identify potential errors or areas for improvement in the code (perhaps using a static analysis tool or another LLM call).

    Prompt 4: Rewrite or refine the code based on the identified issues.

    Prompt 5: Add documentation or test cases.
```

This modular structure reduces the operational complexity for the large language model at each step. Critically, this approach also allows for the insertion of deterministic logic between model calls, enabling intermediate data processing, output validation, and conditional branching within the workflow.

#### Use Case 7: Multimodal and multi-step reasoning
Analyzing datasets with diverse modalities necessitates breaking down the problem into smaller, prompt-based tasks.

Example: interpreting an image that contains a picture with embedded text, labels highlighting specific text segments, and tabular data explaining each label

```text
    Prompt 1: Extract and comprehend the text from the user's image request.

    Prompt 2: Link the extracted image text with its corresponding labels.

    Prompt 3: Interpret the gathered information using a table to determine the required output.
```

#### Code Example
See the LangChain (LCEL) implementation in [Chapter 1: Prompt Chaining — Code Examples](./agentic-design-patterns-code-examples.md#chapter-1-prompt-chaining).

#### References
1. LangChain Documentation on LCEL:
https://python.langchain.com/v0.2/docs/core_modules/expression_language/
2. LangGraph Documentation: https://langchain-ai.github.io/langgraph/
3. Prompt Engineering Guide - Chaining Prompts:
https://www.promptingguide.ai/techniques/chaining
4. OpenAI API Documentation (General Prompting Concepts):
https://platform.openai.com/docs/guides/gpt/prompting
5. Crew AI Documentation (Tasks and Processes): https://docs.crewai.com/
6. Google AI for Developers (Prompting Guides):
https://cloud.google.com/discover/what-is-prompt-engineering?hl=en
7. Vertex Prompt Optimizer
https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/prompt-optimizer