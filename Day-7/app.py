import os
from dotenv import load_dotenv

load_dotenv()
if os.getenv("GROQ_API_KEY"):
    print("Groq key loaded.")
else:
    print("Groq key is missing.")



# BLOCK 21: APPLICATION ENTRY POINT

# BLOCK 1: IMPORTS

from graph import app, config, initial_state
from langgraph.types import Command

print("\nStarting Sweet Crumbs Bakery AI Workforce!")

result = app.invoke(
    initial_state,
    config=config
)

print("\nWorkflow paused for owner approval.")

print("Order Details:")
print(result["order"])

decision = input(
    "\nOwner, approve this order? (yes/no): "
)

final_result = app.invoke(
    Command(resume=decision),
    config=config
)

print("\nFinal Result:")
print(final_result["result"])
