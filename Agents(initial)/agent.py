from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
agent = create_agent(llm, tools=[add, multiply])

while (question := input("\nYou: ")) != "exit":
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    for message in result["messages"]:
        message.pretty_print()  # shows each step: question, tool call, result, answer