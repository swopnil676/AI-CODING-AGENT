"""LangChain coding agent: list, read and write files, and run commands."""
import os
import subprocess
import sys
import threading

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

# MODEL = "gemini-3.8-flash"
MODEL = "openai/gpt-oss-120b"
ASK = threading.Lock()  # one approval prompt at a time

SYSTEM_PROMPT = """You are a coding agent running in the user's terminal.
Use your tools to complete the task, then briefly summarize what you did.
Keep answers short."""


def approved(question):
    with ASK:
        return input(f"  {question} [y/N] ").strip().lower() == "y"


@tool
def list_files(path: str = ".") -> str:
    """List the files in a directory."""
    try:
        return "\n".join(sorted(os.listdir(path))) or "(empty)"
    except OSError as error:
        return f"Error: {error}"


@tool
def read_file(path: str) -> str:
    """Read a text file."""
    if os.path.basename(os.path.realpath(path)).lower() == ".env":
        return "Reading .env is blocked because it holds secrets."
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeError) as error:
        return f"Error: {error}"


@tool
def write_file(path: str, content: str) -> str:
    """Create or overwrite a text file."""
    if not approved(f"Write '{path}'?"):
        return "The user declined to write this file."
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    except OSError as error:
        return f"Error: {error}"
    return f"Saved {path}"


@tool
def run_command(command: str) -> str:
    """Run a shell command and return its output."""
    if not approved(f"Run '{command}'?"):
        return "The user declined to run this command."
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return "Error: the command timed out."
    return (result.stdout + result.stderr).strip() or f"Exit code {result.returncode}"


TOOLS = [list_files, read_file, write_file, run_command]


def build_agent(llm):
    return create_agent(model=llm, tools=TOOLS, system_prompt=SYSTEM_PROMPT)


def main():
    load_dotenv()
    # key = os.getenv("GEMINI_API_KEY")
    # if not key:
    #     sys.exit("Add GEMINI_API_KEY to your .env file.")
    # llm = ChatGoogleGenerativeAI(
    #     model=MODEL, api_key=key,
    #     thinking_level="low", timeout=60, max_retries=1,
    # )
    key = os.getenv("GROQ_API_KEY")
    if not key:
        sys.exit("Add GROQ_API_KEY to your .env file.")
    llm = ChatGroq(
        model=MODEL, api_key=key,
        reasoning_effort="low", timeout=60, max_retries=1,
    )
    agent = build_agent(llm)

    messages = []
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            continue
        try:
            print("\nAgent: ", end="", flush=True)
            stream = agent.stream(
                {"messages": messages + [{"role": "user", "content": question}]},
                {"recursion_limit": 40},
                stream_mode=["messages", "values"],
            )
            for mode, data in stream:
                if mode == "values":
                    state = data
                elif isinstance(data[0], AIMessage):
                    print(data[0].text, end="", flush=True)  # show words as they arrive
            messages = state["messages"]
            print()
        except Exception as error:
            print("Request failed:", error)


if __name__ == "__main__":
    main()