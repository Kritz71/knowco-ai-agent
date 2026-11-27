
import json
import requests

from src.tools import get_product_price


# Ollama's local API address
OLLAMA_URL = "http://localhost:11434/api/chat"

# The AI model running on our computer
MODEL = "qwen2.5:3b"


# Describe the Python function available to the AI
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_product_price",
            "description": (
                "Look up a product's price and details "
                "from the local product database."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {
                        "type": "string",
                        "description": "The name of the product."
                    }
                },
                "required": ["product_name"]
            }
        }
    }
]


def ask_knowco(question):

    # Start a conversation with the AI
    messages = [
        {
            "role": "system",
            "content": (
                "You are KnowCo, a helpful product assistant. "
                "Use the get_product_price tool whenever someone "
                "asks about a product's price or details. "
                "Never invent prices. Only use the tool results."
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    # Send the question and available tool to Ollama
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": messages,
                "tools": tools,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

    except requests.exceptions.ConnectionError:
        return "Error: Cannot connect to Ollama. Make sure Ollama is running."

    except requests.exceptions.Timeout:
        return "Error: The AI model took too long to respond. Try again."

    except requests.exceptions.RequestException as error:
        return f"Error communicating with Ollama: {error}"

    # Read the AI's response
    assistant_message = response.json()["message"]

    # Check whether the AI wants to call a Python function
    tool_calls = assistant_message.get("tool_calls", [])

    # If no tool is needed, return the AI's answer
    if not tool_calls:
        return assistant_message.get("content", "")

    # Add the AI's tool request to the conversation
    messages.append(assistant_message)

    # Execute the requested Python function
    for tool_call in tool_calls:

        function_name = tool_call["function"]["name"]
        arguments = tool_call["function"]["arguments"]

        if function_name == "get_product_price":

            result = get_product_price(
                arguments["product_name"]
            )

            # Send the function result back to the AI
            messages.append({
                "role": "tool",
                "content": json.dumps(result)
            })

    # Ask the AI to explain the tool result
    try:
        final_response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": messages,
                "stream": False
            },
            timeout=120
        )

        final_response.raise_for_status()

    except requests.exceptions.ConnectionError:
        return "Error: Lost connection to Ollama while processing the tool result."

    except requests.exceptions.Timeout:
        return "Error: The AI took too long to generate its final answer."

    except requests.exceptions.RequestException as error:
        return f"Error generating final answer: {error}"

    return final_response.json()["message"]["content"]


# Run KnowCo from the terminal
if __name__ == "__main__":

    print("\nWelcome to KnowCo!")
    print("Your local AI product assistant is ready.")

    question = input("\nYou: ")

    answer = ask_knowco(question)

    print("\nKnowCo:", answer)
