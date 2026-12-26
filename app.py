"""Streamlit UI for a LangChain + Groq coding agent. Run: streamlit run app.py"""
import os
import subprocess
import uuid
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

ROOT = Path.cwd().resolve()
PROMPT = "You are a coding agent. Use your tools to do the task, then reply briefly."


def safe_path(name):
    path = (ROOT / name).resolve()
    if not path.is_relative_to(ROOT) or path.name.lower() == ".env":
        raise ValueError("Access to that path is blocked.")
    return path


def list_files() -> str:
    """List the files in the project folder."""
    return "\n".join(sorted(p.name for p in ROOT.iterdir())) or "(empty)"


def read_file(name: str) -> str:
    """Read a text file in the project folder."""
    try:
        return safe_path(name).read_text(encoding="utf-8")
    except (OSError, ValueError) as error:
        return f"Error: {error}"


def write_file(name: str, content: str) -> str:
    """Create or overwrite a text file in the project folder."""
    try:
        safe_path(name).write_text(content, encoding="utf-8")
    except (OSError, ValueError) as error:
        return f"Error: {error}"
    return f"Saved {name}"


def run_command(command: str) -> str:
    """Run a shell command in the project folder, e.g. python hello.py"""
    try:
        r = subprocess.run(command, shell=True, cwd=ROOT, capture_output=True,
                           text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return "Error: the command timed out."
    return (r.stdout + r.stderr).strip() or f"Exit code {r.returncode}"


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


CSS = """<style>
.hero {padding: 1.4rem 1.6rem; border-radius: 18px; color: white; margin-bottom: 1rem;
       background: linear-gradient(120deg, #4f46e5, #9333ea, #db2777);}
.hero h1 {color: white; margin: 0; padding: 0; font-size: 1.9rem;}
.hero p {margin: .3rem 0 0; opacity: .9;}
.stButton button {border-radius: 12px;}
[data-testid="stChatMessage"] {border: 1px solid rgba(128,128,128,.25); border-radius: 14px;}
</style>"""

EXAMPLES = {
    "👋 Write and run hello.py": "Write hello.py that prints Hello, World! and run it",
    "📂 Explain my files": "List the files and explain what each one does",
    "🧮 Do some math": "What is 125 multiplied by 8, plus 40?",
}


@st.cache_resource
def get_agent():
    llm = ChatGroq(model="openai/gpt-oss-120b", reasoning_effort="low",
                   timeout=60, max_retries=1)
    approval = HumanInTheLoopMiddleware(interrupt_on={"write_file": True, "run_command": True})
    return create_agent(llm, tools=[list_files, read_file, write_file, run_command, add, multiply],
                        system_prompt=PROMPT, middleware=[approval],
                        checkpointer=InMemorySaver())


def send(payload):
    try:
        with st.spinner("Working..."):
            get_agent().invoke(payload, config)
    except Exception as error:
        st.session_state.error = f"{error}\n\nPress 'New chat' and try again."
    st.rerun()


st.set_page_config(page_title="AI Coding Agent", page_icon="🤖")
load_dotenv()
st.markdown(CSS, unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🤖 AI Coding Agent</h1>'
            '<p>Writes, reads and runs code. You approve every change.</p></div>',
            unsafe_allow_html=True)
if not os.getenv("GROQ_API_KEY"):
    st.error("Add GROQ_API_KEY to your .env file, then restart.")
    st.stop()

st.session_state.setdefault("thread", str(uuid.uuid4()))
with st.sidebar:
    if st.button("➕ New chat", type="primary", use_container_width=True):
        st.session_state.thread = str(uuid.uuid4())
        st.session_state.pop("error", None)
    st.subheader("📁 Project files")
    for p in sorted(ROOT.iterdir()):
        if p.is_file() and not p.name.startswith("."):
            st.download_button(f"⬇ {p.name}", p.read_bytes(), p.name,
                               key=f"file-{p.name}", use_container_width=True)
    st.divider()
    st.caption("Model: gpt-oss-120b on Groq")

config = {"configurable": {"thread_id": st.session_state.thread}, "recursion_limit": 40}
state = get_agent().get_state(config)

picked = None
if not state.values.get("messages"):
    st.caption("Try one of these:")
    for column, (label, prompt) in zip(st.columns(len(EXAMPLES)), EXAMPLES.items()):
        if column.button(label, use_container_width=True):
            picked = prompt

for m in state.values.get("messages", []):
    if m.type == "human":
        st.chat_message("user").write(m.text)
    elif m.type == "ai":
        if m.text:
            st.chat_message("assistant").write(m.text)
    elif m.type == "tool":
        with st.expander(f"🔧 {m.name}"):
            st.code(m.content, language=None)

if "error" in st.session_state:
    st.error(st.session_state.error)

# Actions waiting for your permission
pending = [a for i in state.interrupts for a in i.value["action_requests"]]
if pending:
    st.warning("The agent needs your permission:")
    for action in pending:
        args = action["args"]
        if action["name"] == "write_file":
            st.write(f"Write **{args['name']}**")
            st.code(args["content"])
        else:
            st.write("Run this command")
            st.code(args["command"])
    yes, no = st.columns(2)
    if yes.button("✅ Approve", type="primary", use_container_width=True):
        send(Command(resume={"decisions": [{"type": "approve"}] * len(pending)}))
    if no.button("❌ Reject", use_container_width=True):
        reject = {"type": "reject", "message": "The user rejected this action."}
        send(Command(resume={"decisions": [reject] * len(pending)}))

question = st.chat_input("Ask the agent...", disabled=bool(pending)) or picked
if question:
    st.session_state.pop("error", None)
    st.chat_message("user").write(question)
    send({"messages": [{"role": "user", "content": question}]})