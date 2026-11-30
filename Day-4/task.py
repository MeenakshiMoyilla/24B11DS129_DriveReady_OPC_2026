!pip install -q langchain langchain-groq gspread

import os
from google.colab import userdata, auth

# Connect Groq API key
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

# Initialize Groq model
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

print("Groq model connected successfully!")

# Authenticate Google account
auth.authenticate_user()

# Connect Google Sheets
import gspread
from google.auth import default

creds, _ = default()
gc = gspread.authorize(creds)

# Create Google Sheet
sh = gc.create("Sweet Crumbs Orders")
ws = sh.sheet1

# Add column headings
ws.append_row([
    "name",
    "item",
    "qty",
    "date",
    "eggless",
    "total"
])

print("Google Sheet created successfully!")
print("Sheet URL:", sh.url)

# Create Google Sheet
sh = gc.create("Sweet Crumbs Orders")

# Select the first worksheet
ws = sh.sheet1

# Add column headings
ws.append_row([
    "name",
    "item",
    "qty",
    "date",
    "eggless",
    "total"
])

print("Google Sheet created successfully!")
print("Sheet URL:", sh.url)

from typing import Literal
from pydantic import BaseModel, Field
from langchain.tools import tool

# Bakery menu and prices
MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

# Bakery opening hours
HOURS = {
    "monday": "9 am to 8 pm",
    "tuesday": "9 am to 8 pm",
    "wednesday": "9 am to 8 pm",
    "thursday": "9 am to 8 pm",
    "friday": "9 am to 8 pm",
    "saturday": "9 am to 8 pm",
    "sunday": "10 am to 6 pm"
}

# Pydantic Order Model
class Order(BaseModel):
    """A cake order taken from a customer's chat message."""

    name: str = Field(description="Customer's first name")

    item: Literal[
        "plum cake",
        "chocolate cake",
        "cupcake"
    ] = Field(description="Menu item")

    qty: int = Field(
        description="How many",
        ge=1
    )

    date: str = Field(
        description="Pickup date as the customer said it"
    )

    eggless: bool = Field(
        description="True if the customer asked for eggless"
    )


# Tool 1: Get cake price
@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a quantity of one menu item.

    Args:
        item: Menu item, e.g. "plum cake", "chocolate cake" or "cupcake"
        qty: How many the customer wants
    """

    price = MENU.get(item.lower().strip())

    if price is None:
        return f"'{item}' is not on the menu. We have: {', '.join(MENU)}."

    return f"{qty} x {item} = Rs {price * qty}"


# Tool 2: Check bakery opening hours
@tool
def is_open(day: str) -> str:
    """Check the bakery's opening hours for a day of the week."""

    hours = HOURS.get(day.lower().strip())

    return (
        f"Open {hours} on {day}."
        if hours
        else f"'{day}' is not a day of the week."
    )


# Tool 3: Save customer order in Google Sheets
@tool
def log_order(
    name: str,
    item: str,
    qty: int,
    date: str,
    eggless: bool
) -> str:
    """Save a confirmed cake order to the Orders sheet."""

    try:
        order = Order(
            name=name,
            item=item.lower().strip(),
            qty=qty,
            date=date,
            eggless=eggless
        )

    except Exception as e:
        return f"Could not save the order: {e}. Ask the customer to correct it."

    total = MENU[order.item] * order.qty

    ws.append_row([
        order.name,
        order.item,
        order.qty,
        order.date,
        "yes" if order.eggless else "no",
        total
    ])

    return (
        f"Saved: {order.qty} x {order.item} for "
        f"{order.name} on {order.date}, Rs {total}."
    )

print("Menu created successfully!")
print("Pydantic Order model created successfully!")
print("All three tools created successfully!")

from langchain.agents import create_agent

# System instructions for the bakery assistant
SYSTEM = """
ROLE:
You are the friendly order assistant for Sweet Crumbs Home Bakery.

FACTS:
Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Always use get_price for prices and is_open for timings.
Never guess prices or opening hours.

Before using log_order, make sure you have:
- Customer name
- Cake item
- Quantity
- Pickup date

Ask the customer if any information is missing.

After saving an order, read the order back with the total.

FORMAT:
Keep responses under 60 words.
Be friendly.
Reply in English or Telugu, matching the customer.
"""

# Create the AI agent
agent = create_agent(
    model=llm,
    tools=[get_price, is_open, log_order],
    system_prompt=SYSTEM
)

# Conversation history
history = []

# Chat function with memory
def chat(text: str) -> str:
    global history

    try:
        result = agent.invoke({
            "messages": history + [
                {"role": "user", "content": text}
            ]
        })

        history = result["messages"]

        return history[-1].content

    except Exception as e:
        print("Agent error:", e)
        return "Sorry, I'm a little busy. Please try again in a minute."


print("AI Agent created successfully!")
print("Chat function created successfully!")

# Test 1: Check opening hours and cake prices
print("CUSTOMER 1:")
print(chat("Are you open on Sunday? How much are 2 chocolate cakes?"))

print("\n" + "="*50 + "\n")

# Test 2: Place a cake order
print("CUSTOMER 2:")
print(chat("I'm Ravi. Please book 2 eggless chocolate cakes for 24 Dec."))