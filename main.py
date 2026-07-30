# What it does:
# A terminal-based AI chatbot that streams responses in real time and behaves 
# according to a fixed personality defined at the top of the file. It builds on Project 4's 
# streaming chat loop by adding one new element — a system role message injected at the very start 
# of the conversation — which conditions every response the model gives without changing the model 
# itself.

# How it works, in order:

# Loads the Groq API key from .env and creates an OpenAI-compatible client pointed at Groq's endpoint.

# Defines SYSTEM_PROMPT — a plain-text block of instructions (e.g. "You are a Python teacher... explain 
# simply, use real examples, redirect off-topic questions").

# Initializes messages with that system prompt as the first entry — so it's the very first thing
#  the model ever sees.

# Runs an infinite loop: reads user input, skips blank input, exits on exit/quit/bye, and appends
#  each user message to messages.

# Sends the full messages list (system + full history) to client.chat.completions.create(..., stream=True).

# Iterates over the streamed response chunk by chunk, printing each token immediately (flush=True) 
# while also collecting it into assistant_reply.

# Appends the completed assistant_reply back into messages so both the personality and the conversation
#  history persist across turns.

# One-line summary:

# A streaming Llama-3.3-70B chatbot whose entire personality is controlled by a single system-role string, with everything else — memory and real-time output — reused unchanged from Project 4.

# STEP 1 - Import Required Modules

# Used to access environment variables
import os

# Loads variables from the .env file
from dotenv import load_dotenv

# OpenAI SDK (Groq supports the OpenAI API format)
from openai import OpenAI


#
# STEP 2 - Load Environment Variables


load_dotenv()



# STEP 3 - Create the AI Client
#

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


# STEP 4 - Create the System Prompt

SYSTEM_PROMPT = """
You are an experienced Python teacher.

Rules:
- Explain concepts in simple language.
- Give real-world examples.
- Answer in a friendly tone.
- If someone asks a non-Python question,
  politely redirect them back to Python.
"""

"""
The System Prompt defines the AI's personality.

Think of it as the AI's permanent instructions.

System Prompt

↓

How should the AI behave?

↓

User asks question

↓

Assistant answers according to
the System Prompt.
"""



# STEP 5 - Conversation Memory

messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]

"""
Project 4

messages

↓

User

Assistant

User

Assistant


Project 5

messages

↓

System

↓

User

↓

Assistant

↓

User

↓

Assistant


The System message is always placed
at the beginning of the conversation.
"""


# STEP 6 - Exit Commands

EXIT_COMMANDS = ["exit", "quit", "bye"]


# STEP 7 - Start Chat Loop

while True:

    user_input = input("\nYou: ")

    # Ignore empty messages
    if not user_input.strip():
        continue

    # Exit chatbot
    if user_input.lower() in EXIT_COMMANDS:
        print("\nAssistant: Goodbye! 👋")
        break

    # Save user message
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # STEP 8 - Generate Streaming Response

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        stream=True
    )

    assistant_reply = ""

    print("\nAssistant: ", end="", flush=True)

    # Read every streamed chunk
    for chunk in response:

        token = chunk.choices[0].delta.content

        if token:

            print(token, end="", flush=True)

            assistant_reply += token

    print()

    """
    Every chunk only contains the
    newly generated text.

    Chunk 1

    Hello

    Chunk 2

    ,

    Chunk 3

    how

    Chunk 4

    are

    Chunk 5

    you?

    We print every chunk immediately
    while also storing it inside
    assistant_reply.
    """

    # STEP 9 - Save Assistant Reply
    

    messages.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

"""
===============================================
Congratulations!
===============================================

You have now built an AI with

✔ Conversation Memory
✔ Streaming Responses
✔ A Custom Personality

By changing ONLY the System Prompt,
the same language model can become

• Python Teacher
• Fitness Coach
• Interviewer
• Travel Guide
• Resume Reviewer
• Story Writer

The model never changed.

Only its instructions changed.

This is one of the most powerful
features of modern LLMs.
"""