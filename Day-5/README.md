# Day 5 – Memory and RAG: An Agent That Remembers and Looks Things Up

## Course Details
- **Course:** DriveReady OPC 2026 – Agentic AI
- **Day:** 5
- **Project:** Sweet Crumbs Home Bakery AI Assistant
- **Platform:** Google Colab
- **Language:** Python

## Objective

Build an AI agent that can:
1. Remember previous conversations with customers.
2. Search bakery policies and FAQs using RAG.
3. Retrieve relevant information from a vector database.
4. Answer customer questions using stored knowledge.
5. Maintain separate conversation histories for different customers.

## Concepts Covered

### 1. Types of Memory
- Conversation Memory – Short-term memory of the current conversation.
- Customer Memory – Long-term information about customers.
- Knowledge Memory – Business information and documents.

### 2. Conversation Memory
- Threads
- Thread IDs
- InMemorySaver
- LangGraph Checkpointing

### 3. Embeddings
- Converting text into numerical vectors.
- Understanding semantic similarity.

### 4. Vector Database
- Introduction to ChromaDB.
- Creating collections.
- Storing and retrieving documents.

### 5. Chunking
- Dividing large documents into smaller meaningful sections.

### 6. Retrieval-Augmented Generation (RAG)
- Retrieving relevant information.
- Providing context to the AI model.
- Generating answers based on retrieved knowledge.

## Practical Implementation

### Block 1 – Install ChromaDB and Store Bakery FAQs
- Installed ChromaDB.
- Created 12 bakery policy facts.
- Created a vector database collection named `sweet_crumbs_faq`.
- Stored bakery information.
- Tested semantic search.

**Status:** Completed

### Block 2 – Create FAQ Search Tool
- Created a LangChain tool named `search_faq`.
- Connected the tool to ChromaDB.
- Retrieved relevant bakery policies using customer questions.

**Status:** Completed

### Block 3 – Create Agent with Conversation Memory
- Imported `create_agent`.
- Started configuring `InMemorySaver`.
- Attempted to connect the Groq model and existing bakery tools.

**Status:** Pending – Resolving LangChain and LangGraph dependency conflicts.

## Technologies Used
- Python
- Google Colab
- LangChain
- LangChain-Groq
- LangGraph
- ChromaDB
- Groq LLM

## Execution Status

| Task | Status |
|---|---|
| Install ChromaDB | Completed |
| Store 12 bakery FAQs | Completed |
| Create ChromaDB collection | Completed |
| Create `search_faq` tool | Completed |
| Test semantic search | Completed |
| Configure conversation memory | Pending |
| Integrate RAG with AI agent | Pending |
| Test multiple customer threads | Pending |

## Important Learning

- Conversation memory allows an agent to remember previous messages.
- Thread IDs keep different customers' conversations separate.
- Embeddings represent the meaning of text numerically.
- ChromaDB stores and retrieves information using vector similarity.
- RAG helps an AI agent answer questions using external knowledge instead of relying only on its system prompt.

## Future Work
- Resolve package compatibility issues.
- Reconnect the Groq model.
- Restore the bakery tools.
- Recreate the ChromaDB collection if needed after runtime restart.
- Integrate conversation memory and RAG.
- Test the agent with multiple customers.

---
**Project:** Sweet Crumbs Home Bakery AI Assistant  
**Day 5:** Memory and RAG  
**Course:** DriveReady OPC 2026
