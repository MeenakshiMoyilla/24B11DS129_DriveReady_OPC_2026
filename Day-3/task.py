# Install required libraries
!pip install -q langchain langchain-groq

# Import required libraries
import os
from google.colab import userdata

from langchain_groq import ChatGroq

print("Libraries installed and imported successfully!")

# Load Groq API key from Google Colab Secrets
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

# Initialize the LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)

print("Groq model connected successfully!")

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# System prompt
SYSTEM = """
ROLE:
You are a friendly AI assistant for Sweet Crumbs Home Bakery.

BUSINESS FACTS:
- Plum cake: Rs 500
- Chocolate cake: Rs 650
- Cupcake: Rs 80 each
- All cakes have eggless versions.
- Orders require 24 hours' notice.

RULES:
- Never invent prices.
- Never promise delivery times or locations.
- If information is unavailable, say:
  "I'll check with the owner."
- Calculate prices accurately.

RESPONSE FORMAT:
- Be friendly and professional.
- Keep answers short and clear.
"""

print("System prompt created successfully!")

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    ("human", "{question}")
])

print("Prompt template created successfully!")

chain = prompt | llm | StrOutputParser()

print("LangChain chain created successfully!")

response = chain.invoke({
    "question": "Do you make eggless chocolate cakes?"
})

print("AI Assistant:", response)

from langchain_core.prompts import MessagesPlaceholder

print("MessagesPlaceholder imported successfully!")

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])

print("Prompt template updated with memory!")

chain = prompt | llm | StrOutputParser()

print("Memory-enabled chain created successfully!")

history = []

def ask(question: str) -> str:
    answer = chain.invoke({
        "history": history,
        "question": question
    })

    # Store the customer question and AI response
    history.extend([
        ("human", question),
        ("ai", answer)
    ])

    return answer

print("Conversation memory function created!")

print("Customer: Hi, I'm Ravi. Do you make eggless cakes?")
print("Assistant:", ask("Hi, I'm Ravi. Do you make eggless cakes?"))

print("\nCustomer: What's my name?")
print("Assistant:", ask("What's my name?"))

print("Customer: Hi, I'm Ravi. Do you make eggless cakes?")
print("Assistant:", ask("Hi, I'm Ravi. Do you make eggless cakes?"))

print("\nCustomer: What's my name?")
print("Assistant:", ask("What's my name?"))
