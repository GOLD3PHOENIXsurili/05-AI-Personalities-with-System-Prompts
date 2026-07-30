# 🎭 AI Personalities with System Prompts

**Project 5 of the AI Engineering Series**

A single language model that becomes a Python Teacher, a Fitness Coach, a Mock Interviewer, or a Travel Planner — without retraining, fine-tuning, or changing a single line of model configuration. The only thing that changes is one message: the **system prompt**.

<p align="left">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10+-blue.svg">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-green.svg">
  <img alt="Status" src="https://img.shields.io/badge/Status-Complete-brightgreen.svg">
</p>

---

## Table of Contents

- [Why This Project Exists](#-why-this-project-exists)
- [The Core Idea, Explained With an Analogy](#-the-core-idea-explained-with-an-analogy)
- [Conversation Roles](#-conversation-roles)
- [Why Not Just Put Instructions in the User Prompt?](#-why-not-just-put-instructions-in-the-user-prompt)
- [Architecture](#-architecture)
- [What Changes From Project 4](#-what-changes-from-project-4)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Environment Variables](#-environment-variables)
- [Usage](#️-usage)
- [Demo](#-demo)
- [Code Walkthrough](#-code-walkthrough)
- [Concept Deep Dive](#-concept-deep-dive)
- [Try It Yourself — Challenge](#-try-it-yourself--challenge)
- [Concepts Covered](#-concepts-covered)
- [Tech Stack](#-tech-stack)
- [Roadmap](#-roadmap)
- [Troubleshooting](#-troubleshooting)
- [License](#-license)

---

## 🧭 Why This Project Exists

Project 5 introduces exactly **one new concept: the system role.**

Everything else — the chat loop, streaming, conversation memory — is carried over unchanged from Project 4. This narrow scope is intentional. The goal isn't to build something bigger; it's to isolate one idea completely so it's impossible to misunderstand: **the model doesn't change. Only its instructions do.**

That single idea is one of the most practically useful concepts in working with LLMs — it's how every AI product with a "persona," "mode," or "character" actually works under the hood.

---

## 🎬 The Core Idea, Explained With an Analogy

### Imagine You're Hiring an Employee

You hire one person.

- Today you tell them: *"You're a Math Teacher."*
- Tomorrow: *"You're a Travel Guide."*
- The day after: *"You're a Fitness Coach."*

Did the employee change? **No.** Only the instructions changed — and the same person behaves completely differently because of it.

LLMs work exactly the same way.

### Or Think of It Like a Movie Script

The actor is the LLM. Before filming starts, the director gives instructions:

> *"You are Sherlock Holmes. Always speak intelligently. Never reveal that you're an actor."*

The actor performs accordingly for the entire scene. The actor didn't change — only the instructions did.

**The system prompt is the director's instructions.** It's given once, before the "performance" (conversation) begins, and it shapes every response that follows.

---

## 🗣 Conversation Roles

Until Project 4, every conversation used only two roles:

```
User → Assistant → User → Assistant → ...
```

Project 5 introduces a third role that sits **before** everything else:

```
System → User → Assistant → User → Assistant → ...
```

| Role | Purpose |
|---|---|
| **system** | Who is the AI? How should it behave? What rules must it follow? Set once, at the start. |
| **user** | What the human is asking or saying. |
| **assistant** | What the model generates in response. |

The system message isn't a question and it isn't answered directly — it's a standing instruction that quietly shapes every assistant response for the rest of the conversation.

---

## 🤔 Why Not Just Put Instructions in the User Prompt?

It's reasonable to ask: instead of a separate system role, why not just write this?

```text
User: Pretend you're a Python Teacher and explain Lists.
```

The answer is **priority**. A system prompt sits above user messages in the model's instruction hierarchy — similar to how company policy overrides an individual customer request:

```
        Company Rules
              ▲
              │
      Manager Instructions
              ▲
              │
      Customer Request
```

```
        System Prompt
              ▲
              │
         User Prompt
```

A user could try to argue with, ignore, or override an instruction buried in their own message far more easily than they could override a system-level instruction that governs the entire conversation. The system prompt is meant to hold steady across every single user turn — not just the first one.

---

## 🏗 Architecture

### Basic Message Flow

```
                    User
                      │
                      ▼
             User Message
                      │
                      ▼
      +----------------------------+
      |      Conversation          |
      |                            |
      | System Message             |
      | User Message                |
      | Assistant Message            |
      | User Message                   |
      +----------------------------+
                      │
                      ▼
                 LLM Model
                      │
                      ▼
             Assistant Response
```

### Complete Architecture

```
                +----------------------+
                |    System Prompt     |
                | "You are a teacher." |
                +----------+-----------+
                           │
                           ▼
                 +------------------+
                 | Conversation     |
                 | History          |
                 +------------------+
                           │
                           ▼
                     LLM Processes
                           │
                           ▼
                  Assistant Response
```

The system prompt is injected once, at the very beginning of the `messages` list — before any user turn ever happens — and then stays in place for the entire session, silently steering every response the model generates afterward.

---

## 🔁 What Changes From Project 4

Almost nothing. That's the entire point.

**Project 4 — messages list:**
```
messages
  ↓
User → Assistant → User → Assistant → ...
```

**Project 5 — messages list:**
```
messages
  ↓
System → User → Assistant → User → Assistant → ...
```

One extra message, placed first. That's it. Yet it completely changes how the AI behaves for the rest of the conversation — the streaming loop, the memory logic, and the chunk-by-chunk output are all identical to Project 4.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 🎭 Custom AI Personalities | Same model, fully different behavior via one prompt |
| ⚡ Real-Time Streaming | Carried over from Project 4 — tokens print as they're generated |
| 🧠 Conversation Memory | Full history retained, system message included |
| 🔑 Secure Config | API key managed via `.env` |
| 🤖 Groq + Llama 3.3 70B | Same model as every other project in the series |
| 🐍 ~5 New Lines of Code | The entire new concept, on top of Project 4 |

---

## 📂 Project Structure

```text
05-AI-Personalities-System-Prompts/
│
├── main.py             # Entry point — system prompt + streaming chat loop
├── requirements.txt     # Python dependencies
├── .gitignore            # Ignores .env and local artifacts
├── .env                    # Your local API key (not committed)
├── .env.example              # Template for required environment variables
├── LICENSE                     # MIT License
└── README.md                    # You are here
```

---

## 📦 Requirements

- Python 3.10 or higher
- A free [Groq API key](https://console.groq.com/keys)

`requirements.txt`:
```text
openai
python-dotenv
```

---

## 🔧 Installation

**1. Clone the repository**
```bash
git clone <your-repository-url>
cd 05-AI-Personalities-System-Prompts
```

**2. (Recommended) Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

```bash
cp .env.example .env
```

`.env.example`:
```env
GROQ_API_KEY=your_groq_api_key_here
```

> `.env` is git-ignored by default — never commit real API keys.

---

## ▶️ Usage

```bash
python main.py
```

Type a message and press **Enter**. Type `exit`, `quit`, or `bye` to end the session.

To change the AI's personality, edit the `SYSTEM_PROMPT` variable at the top of `main.py` and rerun — no other code changes needed.

---

## 🎬 Demo

```text
You: What's a list in Python?

Assistant: Great question! Think of a Python list like a shopping
cart — you can add items, remove them, and even check what's inside
at any time. Here's a quick example:

my_cart = ["apples", "bread", "milk"]

...
```

Now change only the system prompt to a Fitness Coach persona and ask the exact same underlying question style:

```text
You: What's a good way to build a habit?

Assistant: Love this question! Think of habit-building like reps in
the gym — small, consistent effort beats occasional bursts. Start
with just 2 minutes a day...
```

Same model. Same code. Different personality — because of one message.

---

## 🧩 Code Walkthrough

### Step 1 — Import Required Modules
Standard setup: `os` for environment variables, `dotenv` to load the `.env` file, and the `OpenAI` client (Groq is OpenAI-API-compatible).

### Step 2 — Load Environment Variables
`load_dotenv()` reads `.env` so `GROQ_API_KEY` becomes accessible via `os.getenv(...)`.

### Step 3 — Create the AI Client
Same as Project 4 — points the OpenAI SDK at Groq's endpoint instead of OpenAI's.

### Step 4 — Create the System Prompt *(new)*
```python
SYSTEM_PROMPT = """
You are an experienced Python teacher.

Rules:
- Explain concepts in simple language.
- Give real-world examples.
- Answer in a friendly tone.
- If someone asks a non-Python question,
  politely redirect them back to Python.
"""
```
This is the AI's entire personality, defined in plain text. No special syntax, no config file — just clear, direct instructions.

### Step 5 — Conversation Memory *(modified)*
```python
messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]
```
In Project 4, `messages` started as an empty list. Here, it starts with the system message already inside it — so it's the very first thing the model sees, before any user input exists.

### Step 6 — Exit Commands
Unchanged from Project 4.

### Step 7 — Chat Loop
Unchanged from Project 4 — read input, ignore blanks, check for exit commands, save the user message into `messages`.

### Step 8 — Generate Streaming Response
Unchanged from Project 4 — `stream=True`, loop over chunks, print each token immediately with `flush=True`, and build `assistant_reply` in parallel so it can be saved afterward.

### Step 9 — Save Assistant Reply
Unchanged from Project 4 — the complete reply is appended to `messages` so the model remembers what it said, on top of still remembering who it's supposed to be.

**Total new code compared to Project 4: the `SYSTEM_PROMPT` string, and one dictionary inside the initial `messages` list.** Everything else — memory, streaming, the loop itself — is identical.

---

## 📘 Concept Deep Dive

### What is a System Prompt?

A system prompt is a message with `"role": "system"` placed at the very beginning of the conversation. It defines the AI's identity, behavior rules, and constraints for the entire session — as opposed to `user` and `assistant` messages, which represent the back-and-forth conversation itself.

### Why does the system role have higher priority than the user role?

Models are trained to treat system-level instructions as more authoritative than user messages, similar to how a company's policies take precedence over an individual customer's request. This makes system prompts reliable for enforcing consistent behavior — tone, persona, boundaries — even as users try different phrasings or ask off-topic questions across many turns.

### Why does the system message go first in the list, and only once?

Order matters because the model processes the conversation top to bottom, and the system message is meant to frame everything that follows — including turns that haven't happened yet. It only needs to be added once, at initialization, because it's already part of `messages` and gets sent along with the full conversation history on every subsequent API call — there's no need to resend or repeat it per turn.

### Does the system prompt get sent every time, or only at the start?

Every time. Each call to `client.chat.completions.create(...)` sends the *entire* `messages` list — system message included — because the API itself has no memory between calls. The illusion of an ongoing, consistent personality is created entirely by resending the full history, system prompt and all, on every single turn.

### Can the system prompt be changed mid-conversation?

Yes — since it's just an entry in a Python list, it can be edited or replaced at any point (for example, `messages[0]["content"] = new_prompt`). Doing so mid-conversation will shift the AI's behavior from that point forward, though earlier assistant replies generated under the old persona will still be present in the visible history.

### Does changing the system prompt "retrain" the model?

No. The underlying model — its weights, its knowledge, its capabilities — never changes. A system prompt only changes what instructions the model is conditioned on for that specific conversation. This is why the exact same `llama-3.3-70b-versatile` model can behave as a teacher, a coach, or an interviewer purely based on which text is placed in that one message.

### Why keep the system prompt out of the user message entirely?

Blending it into the user's own message (*"Pretend you're a teacher and explain X"*) makes the instruction just one more thing the user said — no more authoritative than anything else they type, and easy to accidentally override in a later message. Keeping it in a dedicated system role keeps the instruction stable and separate from the actual conversation content.

---

## 🎯 Try It Yourself — Challenge

Change only the `SYSTEM_PROMPT` string and rerun the chatbot. Nothing else in the code needs to change. Try turning the same model into:

- 👨‍🏫 Python Teacher
- 💪 Fitness Coach
- 💼 Mock Interviewer
- ✈️ Travel Planner
- 📄 Resume Reviewer
- 📚 History Teacher
- 🍳 Chef
- 🧠 Motivational Coach

This is the exact lesson of Project 5: **the model stays the same — only its instructions change.**

---

## 📚 Concepts Covered

- The system role and its place in conversation architecture
- Instruction hierarchy (system > user)
- How a single prompt shapes an entire conversation's tone and behavior
- Reusing streaming and memory logic across projects without modification
- Prompt design as a lightweight alternative to fine-tuning

---

## 🛠 Tech Stack

- **Language:** Python
- **SDK:** OpenAI Python SDK
- **Inference:** Groq API (Llama 3.3 70B Versatile)
- **Config:** python-dotenv

---

## 🗺 Roadmap

This is Project 5 in the AI Engineering Series.

| # | Project | Concept |
|---|---|---|
| 1 | Chat Completion | ✅ |
| 2 | Tool Calling | ✅ |
| 3 | Memory | ✅ |
| 4 | Streaming | ✅ |
| 5 | System Prompts | ✅ (this project) |
| 6 | Documents & RAG | 🔜 |
| 7 | Vector Databases | 🔜 |
| 8 | Web Search | 🔜 |
| 9 | Complete AI Agent | 🔜 |
| 10 | Multi-Agent Systems | 🔜 |
| 11 | MCP | 🔜 |
| 12 | Production Deployment | 🔜 |

**Next up — Project 6: Documents & RAG.** The chatbot will learn to answer questions grounded in content from uploaded documents instead of relying purely on the model's built-in knowledge.

---

## 🩺 Troubleshooting

| Issue | Likely Cause | Fix |
|---|---|---|
| `AuthenticationError` | Missing or invalid API key | Confirm `GROQ_API_KEY` is set correctly in `.env` |
| AI ignores its persona | System prompt too vague, or contradicted by user instructions | Make rules explicit and specific in `SYSTEM_PROMPT` |
| No streaming effect | Terminal buffering | Ensure `flush=True` is set on `print()` calls |
| `ModuleNotFoundError` | Dependencies not installed | Run `pip install -r requirements.txt` |
| Empty replies | Blank input submitted | Blank messages are skipped by design — type an actual message |

---

## 📄 License

This project is licensed under the MIT License — created for educational purposes as part of the **AI Engineering Series**.