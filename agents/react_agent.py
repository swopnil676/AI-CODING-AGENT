"""LangChain ReAct agent that prints each action and observation."""
import ast
import operator
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

# MODEL = "gemini-3.8-flash"
MODEL = "openai/gpt-oss-120b"
ROOT = Path.cwd().resolve()
OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.Mod: operator.mod, ast.USub: operator.neg,
}


def safe_path(path):
    full = (ROOT / path).resolve()
    if not full.is_relative_to(ROOT) or full.name.lower() == ".env":
        raise PermissionError("access to that path is blocked")
    return full


@tool
def calculator(expression: str) -> str:
    """Do arithmetic, for example (12 + 3) * 4."""
    def walk(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.operand))
        raise ValueError("only + - * / % and numbers are allowed")

    try:
        return str(walk(ast.parse(expression, mode="eval").body))
    except Exception as error:
        return f"Error: {error}"


@tool
def list_files(path: str = ".") -> str:
    """List the files in a folder."""
    try:
        return "\n".join(sorted(p.name for p in safe_path(path).iterdir())) or "(empty)"
    except OSError as error:
        return f"Error: {error}"


@tool
def read_file(path: str) -> str:
    """Read a text file."""
    try:
        return safe_path(path).read_text(encoding="utf-8")[:5000]
    except (OSError, UnicodeError) as error:
        return f"Error: {error}"


def build_agent(llm):
    return create_agent(model=llm, tools=[calculator, list_files, read_file])


def react(agent, question):
    answer = ""
    inputs = {"messages": [{"role": "user", "content": question}]}
    for update in agent.stream(inputs, {"recursion_limit": 20}, stream_mode="updates"):
        for data in update.values():
            for message in (data or {}).get("messages", []):
                if message.type == "tool":
                    print(f"Observation: {message.content}")
                elif message.tool_calls:
                    for call in message.tool_calls:
                        print(f"Action: {call['name']}({call['args']})")
                else:
                    answer = message.text
    return answer


def main():
    load_dotenv()
    # key = os.getenv("GEMINI_API_KEY")
    # if not key:
    #     sys.exit("Add GEMINI_API_KEY to your .env file.")

    # llm = ChatGoogleGenerativeAI(
    #     model=MODEL, api_key=key,
    #     thinking_level="low",
    #     timeout=60,
    #     max_retries=1,
    # )
    key = os.getenv("GROQ_API_KEY")
    if not key:
        sys.exit("Add GROQ_API_KEY to your .env file.")

    llm = ChatGroq(
        model=MODEL, api_key=key,
        reasoning_effort="low", timeout=60, max_retries=1,
    )
    agent = build_agent(llm)

    while True:
        question = input("\nYou: ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if question:
            try:
                print("\nAgent:", react(agent, question))
            except Exception as error:
                print("Request failed:", error)


if __name__ == "__main__":
    main()