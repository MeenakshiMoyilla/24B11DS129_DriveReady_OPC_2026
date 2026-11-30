# Day 3 – Your First Agent: What an Agent Is and LangChain

## Objective
To understand AI agents, their components, the agent loop, and how to build a basic AI assistant using LangChain and Groq.

## Concepts Learned
- Difference between a chatbot and an AI agent.
- Four main components of an AI agent:
  - Brain (LLM)
  - Instructions (System Prompt)
  - Tools
  - Memory
- Agent loop: Think → Act → Observe → Repeat.
- Three levels of AI systems.
- When to use plain Python, an LLM call, or an AI agent.
- Introduction to LangChain.
- Prompt templates and chains.
- Conversation memory.

## Practical Implementation

### Project: Sweet Crumbs Home Bakery AI Assistant

Built a basic customer-support assistant for Sweet Crumbs Home Bakery using LangChain and Groq.

### Technologies Used
- Python
- Google Colab
- LangChain
- LangChain-Groq
- Groq LLM (`openai/gpt-oss-20b`)

### Business Information
- Plum Cake – ₹500
- Chocolate Cake – ₹650
- Cupcake – ₹80 each
- Eggless cake options available.
- Orders require 24 hours' notice.

### Features Implemented
1. Connected the Groq LLM using an API key.
2. Created a system prompt with bakery information and instructions.
3. Built a prompt template using `ChatPromptTemplate`.
4. Created a LangChain chain using the pipeline:
   `Prompt → LLM → Output Parser`
5. Added conversation memory using `MessagesPlaceholder`.
6. Created an `ask()` function to maintain conversation history.
7. Tested whether the assistant could remember customer information.

## Learning Outcome
Learned how to create a basic conversational AI assistant using LangChain, connect it to an LLM, provide business-specific instructions, and maintain conversation history.

## Future Improvements
- Add Python tools for checking prices and order availability.
- Create test cases to evaluate assistant responses.
- Convert the basic assistant into a tool-using AI agent.

## Status
Day 3 practical work: In progress.
