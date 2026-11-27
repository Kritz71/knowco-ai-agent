# KnowCo — Local AI Agent with Tool Calling

KnowCo is a beginner-friendly local AI agent built using Python and Ollama. It can understand product-related questions, decide when to call a Python function, retrieve product information from a local JSON database, and generate an answer using the retrieved data.

## Features

- Local AI inference using Ollama.
- Function calling (tool use).
- Product lookup from a local JSON database.
- Handles products that are not found.
- Automated tests using pytest.
- No paid AI API key required.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| Ollama | Runs the local AI model |
| Qwen 2.5 3B | Language model |
| Requests | Connects Python to Ollama |
| JSON | Stores product information |
| Pytest | Automated testing |

## Project Structure

```text
knowco-ai-agent/
├── data/
│   └── products.json
├── src/
│   ├── agent.py
│   └── tools.py
├── tests/
│   └── test_tools.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

KnowCo follows an AI tool-calling workflow:

1. The user asks a product-related question.
2. The AI model receives the question and available tool description.
3. The AI decides whether to call `get_product_price`.
4. Python executes the function.
5. The function searches the local `products.json` database.
6. The result is returned to the AI model.
7. The AI generates a final response using the retrieved information.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Kritz71/knowco-ai-agent.git
cd knowco-ai-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull qwen2.5:3b
```

### 5. Run KnowCo

```bash
python -m src.agent
```

## Example Interaction

**User:**

What is the price of iPhone 15?

**KnowCo:**

The price of the iPhone 15 in Indian Rupees (INR) is ₹59,999.

*Note: The prices in this project are sample values stored locally. They are not live market prices.*

## Run Tests

Execute the automated tests:

```bash
python -m pytest -v
```

All three current tests cover:

- iPhone 15 price lookup.
- Samsung S24 price lookup.
- Handling a product that does not exist.

## What I Learned

- Connecting a local AI model to a Python application.
- Understanding AI function calling and tool-use workflows.
- Building Python functions as tools for an AI agent.
- Reading and processing JSON data.
- Handling API communication and errors.
- Writing automated tests using pytest.

## Future Improvements

- Add more tools and product operations.
- Support product comparisons.
- Build a web-based user interface.
- Integrate live product information sources.

---

**KnowCo** — Exploring practical agentic AI through local models and Python tool calling.