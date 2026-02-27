"""
llm_file_assistant.py

LLM-powered File Assistant with Tool Calling
"""

import json
import os
from openai import OpenAI
from dotenv import load_dotenv

from fs_tools import read_file, list_files, write_file, search_in_file


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# =========================
# TOOL DEFINITIONS (Schema)
# =========================

tools = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a resume file (PDF, TXT, DOCX)",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"}
                },
                "required": ["filepath"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List files in a directory",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {"type": "string"},
                    "extension": {"type": "string"}
                },
                "required": ["directory"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_in_file",
            "description": "Search keyword in a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "keyword": {"type": "string"}
                },
                "required": ["filepath", "keyword"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filepath", "content"]
            }
        }
    }
]


# =========================
# TOOL EXECUTION MAP
# =========================

def execute_tool(name, arguments):
    if name == "read_file":
        return read_file(**arguments)

    elif name == "list_files":
        return list_files(**arguments)

    elif name == "search_in_file":
        return search_in_file(**arguments)

    elif name == "write_file":
        return write_file(**arguments)

    else:
        return {"error": "Unknown tool"}


# =========================
# MAIN LLM HANDLER
# =========================

def handle_query(user_query: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a smart file assistant."},
            {"role": "user", "content": user_query}
        ],
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    # If LLM wants to call tool
    if message.tool_calls:
        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            print(f"\n🔧 Calling Tool: {tool_name}")
            print("Arguments:", arguments)

            tool_result = execute_tool(tool_name, arguments)

            # Send tool result back to LLM
            second_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a smart file assistant."},
                    {"role": "user", "content": user_query},
                    message,
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(tool_result)
                    }
                ]
            )

            return second_response.choices[0].message.content

        return message.content or "No response generated."


# =========================
# RUN LOOP
# =========================

if __name__ == "__main__":
    while True:
        query = input("\nAsk: ")
        if query.lower() in ["exit", "quit"]:
            break

        answer = handle_query(query)
        print("\n🤖 Response:")
        print(answer)