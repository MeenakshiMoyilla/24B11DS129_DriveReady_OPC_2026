# Day 4 – Tools, Structured Output and Google Sheets

## Project: Sweet Crumbs Home Bakery AI Assistant

### Objective
To build an AI-powered bakery assistant using LangChain, Groq, Pydantic and Google Sheets.

The assistant can answer customer questions, check bakery opening hours, calculate cake prices and save customer orders.

### Technologies Used
- Python
- Google Colab
- LangChain
- Groq API
- Pydantic
- Google Sheets
- gspread

### Features Implemented

1. **Menu Management:** Stores cake names and their prices.
2. **Opening Hours:** Provides bakery timings for all seven days.
3. **Price Calculation:** Calculates the total price based on the selected item and quantity.
4. **Structured Output:** Uses a Pydantic model to define and validate customer order details.
5. **Order Management:** Saves customer orders in Google Sheets.
6. **AI Agent:** Uses LangChain's `create_agent()` to connect the Groq model with Python tools.
7. **Conversation Memory:** Maintains conversation history using a Python list.

### Tools Created

| Tool | Purpose |
|---|---|
| `get_price()` | Calculates cake prices |
| `is_open()` | Checks bakery opening hours |
| `log_order()` | Saves customer orders in Google Sheets |

### Menu and Pricing

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

### Test Cases Performed

**Test 1: Check Opening Hours**

Customer: Are you open on Sunday?

Expected: The assistant provides Sunday opening hours (10 AM to 6 PM).

**Test 2: Check Cake Price**

Customer: How much are 2 chocolate cakes?

Expected: ₹1,300.

**Test 3: Place an Order**

Customer: I'm Ravi. Please book 2 eggless chocolate cakes for 24 Dec.

Expected: The assistant confirms the order and calculates the total as ₹1,300.

### Learning Outcomes

- Learned how to create LangChain tools using `@tool`.
- Understood Pydantic models and field validation.
- Learned how to connect Google Sheets with Python using gspread.
- Learned how to create an AI agent using `create_agent()`.
- Understood how an AI agent uses tools to perform tasks.
- Implemented conversation memory.

### Completion Status

Core implementation and initial conversational tests completed.

Pending:
- Verify Ravi's order in Google Sheets.
- Inspect the agent execution trace.
- Test invalid menu items, missing dates and zero quantities.

### Conclusion

Successfully developed the initial version of the Sweet Crumbs Home Bakery AI Assistant using LangChain and Groq. The project demonstrates how AI agents can use tools, validate structured information and interact with Google Sheets to automate business operations.
