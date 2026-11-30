# DAY 2: PROMPTS, MEMORY AND THE PYTHON AGENTS NEED

# --------------------------------------------------
# 1. SETUP: CONNECT TO GROQ API
# --------------------------------------------------

!pip install -q openai

from google.colab import userdata
from openai import OpenAI, RateLimitError, APIConnectionError
import json
import functools

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"

print("Groq API connected successfully!")


# --------------------------------------------------
# 2. BAKERY MENU USING A PYTHON DICTIONARY
# --------------------------------------------------

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

print("Bakery Menu:")
for item, price in MENU.items():
    print(f"{item.title()}: Rs. {price}")


# --------------------------------------------------
# 3. SYSTEM PROMPT
# ROLE, FACTS, RULES AND FORMAT
# --------------------------------------------------

SYSTEM = f"""
ROLE:
You are a friendly assistant for Sweet Crumbs Home Bakery.

FACTS:
Menu and prices in rupees:
{json.dumps(MENU)}

Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Never promise a delivery time.
If information is not available in the facts,
say "I'll check with the owner."

FORMAT:
Keep replies under 50 words.
Be friendly and professional.
Reply in English or Telugu according to the customer.
Remember the customer's name and order during the chat.
"""

print("System prompt created successfully!")


# --------------------------------------------------
# 4. FUNCTION WITH TYPE HINTS AND DOCSTRING
# --------------------------------------------------

def get_price(item: str, qty: int = 1) -> int:
    """
    Return the total price in rupees
    for a menu item and quantity.
    """
    item = item.lower().strip()

    if item not in MENU:
        raise ValueError("This item is not available on the menu.")

    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return MENU[item] * qty


# --------------------------------------------------
# 5. DECORATOR TO LOG FUNCTION CALLS
# --------------------------------------------------

def log_call(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        result = func(*args, **kwargs)

        print(
            f"[LOG] {func.__name__}"
            f"{args} -> {result!r}"
        )

        return result

    return wrapper


@log_call
def calculate_order_price(item: str, qty: int = 1) -> int:
    """Calculate the total bakery order price."""
    return get_price(item, qty)


print("\nPrice Calculation Test:")
print("Total for 6 cupcakes:",
      calculate_order_price("cupcake", 6))


# --------------------------------------------------
# 6. CONVERSATION MEMORY
# --------------------------------------------------

history = [
    {
        "role": "system",
        "content": SYSTEM
    }
]

MAX_TURNS = 8


def chat(user_text: str) -> str:
    """
    Send a customer message to the LLM
    and maintain conversation history.
    """

    history.append({
        "role": "user",
        "content": user_text
    })

    # Keep the system prompt and recent messages.
    recent = [history[0]] + history[1:][-MAX_TURNS:]

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=recent,
            temperature=0.3
        )

        reply = response.choices[0].message.content

    except RateLimitError:

        reply = "We're a little busy. Please try again in a minute."

    except APIConnectionError:

        reply = "I can't reach the server right now. Please try again shortly."

    except Exception as error:

        print("Error:", error)
        reply = "Sorry, something went wrong. Please try again."

    history.append({
        "role": "assistant",
        "content": reply
    })

    return reply


# --------------------------------------------------
# 7. FEW-SHOT EXAMPLE: CUSTOMER MESSAGE CLASSIFIER
# --------------------------------------------------

def classify_customer_message(message: str) -> str:
    """
    Classify a customer message as order,
    question or complaint using examples.
    """

    messages = [
        {
            "role": "system",
            "content": """
Classify bakery customer messages.

Return only one label:
order
question
complaint

Examples:
Customer: I need two plum cakes.
Label: order

Customer: Do you have eggless cakes?
Label: question

Customer: My cake was damaged.
Label: complaint
"""
        },
        {
            "role": "user",
            "content": message
        }
    ]

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0
        )

        return response.choices[0].message.content.strip().lower()

    except Exception as error:

        print("Classification error:", error)
        return "unable to classify"


# --------------------------------------------------
# 8. JSON ORDER EXTRACTION
# --------------------------------------------------

def extract_order_details(message: str):
    """
    Extract customer order details as JSON
    and convert them into a Python dictionary.
    """

    prompt = f"""
Extract the bakery order details from this message:

{message}

Return ONLY valid JSON with these fields:
name, item, qty, date, eggless.

Use null for any information that is not provided.
Do not include Markdown code fences.
"""

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        result = response.choices[0].message.content

        order = json.loads(result)

        print("Extracted Order:")
        print(json.dumps(order, indent=4))

        return order

    except json.JSONDecodeError:

        print("The model did not return valid JSON.")
        return None

    except Exception as error:

        print("JSON extraction error:", error)
        return None


# --------------------------------------------------
# 9. TEST THE FEW-SHOT CLASSIFIER
# --------------------------------------------------

print("\nFew-Shot Classification Test:")

test_message = "I want to order two chocolate cakes."

print("Customer:", test_message)
print("Category:", classify_customer_message(test_message))


# --------------------------------------------------
# 10. TEST JSON EXTRACTION
# --------------------------------------------------

print("\nJSON Extraction Test:")

sample_order = (
    "Hi, I am Ravi. I need 2 plum cakes "
    "for Friday. Both should be eggless."
)

extract_order_details(sample_order)


# --------------------------------------------------
# 11. CHATBOT INTERACTION
# --------------------------------------------------

print("\nWelcome to Sweet Crumbs Home Bakery!")
print("Type 'bye' or 'exit' to stop the chatbot.\n")

while True:

    user_input = input("You: ").strip()

    if user_input.lower() in ("bye", "exit", "quit"):

        print("Bot: Thank you for visiting Sweet Crumbs!")
        break

    if not user_input:
        print("Bot: Please enter a message.")
        continue

    print("Bot:", chat(user_input))

import sys
import subprocess

subprocess.check_call([
    sys.executable, "-m", "pip", "install", "-q", "openai"
])
