# Day 7 – Bakery Order Approval Workflow

## Project Overview

This project implements an AI-powered bakery order approval workflow using LangGraph.

The workflow extracts customer order details, requests human approval, and either saves the approved order or declines it.

## Technologies Used

- Python
- LangGraph
- LangChain
- Groq LLM (`openai/gpt-oss-120b`)
- Pydantic
- CSV

## Project Structure

```text
AgentiAI/
│
├── data/
│   └── orders.csv
│
├── tests/
│   └── tests.csv
│
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Workflow

1. **Sales Agent:** Extracts customer order details using Pydantic structured output.
2. **Owner Approval:** Pauses the workflow and waits for human approval.
3. **Operations Agent:** Saves approved orders into `data/orders.csv`.
4. **Decline Agent:** Handles rejected orders without saving them.

## Key Concepts

- LangGraph StateGraph
- State management
- Conditional routing
- Human-in-the-loop using `interrupt()`
- Workflow resumption using `Command(resume=...)`
- MemorySaver checkpointing
- CSV file handling

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

### 3. Run the application

```bash
python app.py
```

### 4. Approve or reject an order

Enter `yes` to approve an order or `no` to reject it when prompted.

## Testing

- Approval test: Verified that approved orders are saved in the CSV file.
- Rejection test: Verified that rejected orders are not saved.

## Result

Successfully implemented and tested a human-in-the-loop bakery order approval workflow using LangGraph.
