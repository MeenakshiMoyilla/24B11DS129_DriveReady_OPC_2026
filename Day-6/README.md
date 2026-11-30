# Day 6 – Workflows, Planning and LangGraph

## Course Details
- **Course:** DriveReady OPC 2026 – Agentic AI
- **Level:** Level 3 – Multi-agent
- **Day:** 6
- **Session:** 1 of 3
- **Project:** Sweet Crumbs Home Bakery AI Assistant
- **Platform:** Google Colab
- **Language:** Python

## Objective

Build a LangGraph workflow that classifies customer messages and routes them to the correct specialized AI agent.

The workflow contains three routes:
1. FAQ – answers customer questions.
2. Order – handles cake orders.
3. Other – handles greetings and unrelated messages.

## Concepts Covered

### 1. Workflows vs AI Agents
- Fixed execution paths
- Dynamic decision-making
- Combining workflows and agents

### 2. Planning Techniques
- Chain-of-Thought (CoT)
- ReAct
- Plan-and-Execute

### 3. Python Router
- Message classification
- if / elif / else
- Intent-based routing

### 4. LangGraph State
- TypedDict
- Shared state
- State updates

### 5. Nodes and Edges
- StateGraph
- Nodes
- Edges
- START and END
- Graph compilation

### 6. Conditional Edges
- Routing functions
- Conditional execution
- Intent mapping

### 7. Graph Execution
- Graph visualization
- graph.invoke()
- graph.stream()
- Streamed execution updates

### 8. Agents Inside a Workflow
- Specialized FAQ agent
- Specialized Order agent
- Separate tools and prompts
- Workflow-based coordination

## Practical Implementation

### Block 0 – Environment Check
- Imported LangChain and LangGraph components.
- Checked required package imports.

### Block 1 – State and Classifier
- Created `BakeryState` using TypedDict.
- Created `Intent` using Pydantic and Literal.
- Connected the structured-output classifier to the Groq model.

### Block 2 – Specialized Agents
- Created `FAQ_PROMPT`.
- Created `ORDER_PROMPT`.
- Created `faq_agent`.
- Created `order_agent`.
- Assigned separate tools to each agent.

### Block 3 – Nodes and Edges
Created four nodes:
- `classify`
- `answer_faq`
- `take_order`
- `other`

Created conditional routing and connected all paths to END.

### Block 4 – Graph Visualization
- Visualized the workflow using Mermaid.
- Displayed the graph in Google Colab.

### Block 5 – Workflow Testing
Tested four customer messages:
- Delivery question
- Cake order
- Greeting
- Allergy question

### Block 6 – Additional Testing
Tested extra messages to check intent classification and routing accuracy.

## Technologies Used
- Python
- Google Colab
- LangChain
- LangChain-Groq
- LangGraph
- Pydantic
- Groq LLM
- IPython Display

## Execution Status

| Task | Status |
|---|---|
| Environment verification | Pending |
| State and classifier | Pending |
| FAQ and Order agents | Pending |
| Nodes and edges | Pending |
| Conditional routing | Pending |
| Graph compilation | Pending |
| Graph visualization | Pending |
| Customer message testing | Pending |
| Additional testing | Pending |

Update each status to Completed after successfully executing and verifying that block.

## Key Learning

- A workflow follows a predefined execution path.
- An AI agent can make decisions and choose tools.
- LangGraph represents workflows using nodes and edges.
- State carries information between nodes.
- Conditional edges determine which node executes next.
- Specialized agents perform focused tasks with only the tools they need.
- Streaming helps us observe each step of graph execution.

## Future Work

- Build a custom workflow for another business.
- Add conversation memory using a checkpointer.
- Add owner approval before saving orders.
- Improve intent classification with additional examples.

---

**Project:** Sweet Crumbs Home Bakery AI Assistant  
**Day:** 6 – Workflows, Planning and LangGraph  
**Course:** DriveReady OPC 2026
