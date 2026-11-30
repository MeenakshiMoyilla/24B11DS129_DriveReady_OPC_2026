!pip install -q openai

from google.colab import userdata
from openai import OpenAI

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

print("Groq connection successful!")

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user", "content": "What is Artificial Intelligence?"}
    ]
)

print(response.choices[0].message.content)

SYSTEM = """
ROLE:
You are the assistant for Sweet Crumbs Home Bakery.

FACTS:
We bake to order.
Orders need 24 hours' notice.
All cakes have eggless versions.
Plum cake Rs 500.
Chocolate cake Rs 650.
Cupcake Rs 80.

RULES:
Never promise a delivery time.
If the answer is not in FACTS, say
"I'll check with the owner."

FORMAT:
Under 50 words.
Be friendly.
Reply in English or Telugu matching the customer.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    messages=[
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": "Can I get an eggless cake today evening?"}
    ]
)

print(response.choices[0].message.content)
print(response.usage)

def test_temperature(temp):
    for i in range(3):
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            temperature=temp,
            messages=[
                {
                    "role": "user",
                    "content": "Write a one-line tagline for Sweet Crumbs."
                }
            ]
        )

        print(response.choices[0].message.content)

print("LOW TEMPERATURE")
test_temperature(0.2)

print("\nHIGH TEMPERATURE")
test_temperature(1.2)

SYSTEM_WITHOUT_FACTS = """
You are an assistant for Sweet Crumbs Home Bakery.

RULES:
Be friendly.
If you do not know something, try to help the customer.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": SYSTEM_WITHOUT_FACTS},
        {"role": "user", "content": "Do you deliver to Kakinada?"}
    ]
)

print(response.choices[0].message.content)

def ask(question):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

print(ask("My name is Ravi."))
print(ask("What is my name?"))

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user", "content": "My name is Ravi."},
        {"role": "assistant", "content": "Nice to meet you, Ravi!"},
        {"role": "user", "content": "What is my name?"}
    ]
)

print(response.choices[0].message.content)

def check_tokens(question):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": question}
        ]
    )

    print("Question:", question)
    print("Answer:", response.choices[0].message.content)
    print("Prompt tokens:", response.usage.prompt_tokens)
    print("Completion tokens:", response.usage.completion_tokens)
    print("Total tokens:", response.usage.total_tokens)
    print("-" * 40)


check_tokens("What are the benefits of learning Artificial Intelligence?")

check_tokens("కృత్రిమ మేధస్సు నేర్చుకోవడం వల్ల కలిగే ప్రయోజనాలు ఏమిటి?")

MY_SYSTEM = """
ROLE:
You are a friendly assistant for Bright Future Tuition Centre.

FACTS:
Classes are available for classes 6 to 10.
Subjects include Maths, Science and English.
Monthly fee is Rs 1500.
Classes are conducted from Monday to Saturday.
Demo classes are available.

RULES:
Do not invent fees.
Do not promise unavailable seats.
If information is missing, say "Please contact the centre."

FORMAT:
Give short and friendly answers.
"""

questions = [
    "What subjects do you teach?",
    "What is the monthly fee?",
    "Do you provide demo classes?"
]

for question in questions:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        messages=[
            {"role": "system", "content": MY_SYSTEM},
            {"role": "user", "content": question}
        ]
    )

    print("Customer:", question)
    print("Assistant:", response.choices[0].message.content)
    print("-" * 40)
