# 🤖 AI Coding Agent

An intelligent AI-powered coding assistant that converts plain-English instructions into actions within your project folder. Built with **Python, Streamlit, LangChain, and Groq's `gpt-oss-120b`**, it can manage files, generate code, execute commands, and perform calculations using a step-by-step ReAct workflow.

\<p align="center">   \<a href="[https://ai-coding-agent-akzewibnrn2xgxpvxlffw6.streamlit.app/](https://ai-coding-agent-akzewibnrn2xgxpvxlffw6.streamlit.app/)">     \<img src="[https://img.shields.io/badge/Live%20Demo-Open%20App-brightgreen?style=for-the-badge&logo=streamlit](https://img.shields.io/badge/Live%20Demo-Open%20App-brightgreen?style=for-the-badge\&logo=streamlit)" alt="Live Demo">   \</a>   \<a href="[https://github.com/swopnil676/AI-CODING-AGENT](https://github.com/swopnil676/AI-CODING-AGENT)">     \<img src="[https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge\&logo=github)" alt="GitHub Repository">   \</a> \</p>

---

## 📸 Application Preview

\<!-- Upload your application screenshot to the repository and replace the path below -->

\<p align="center">   \<img src="images/app-preview\.png" alt="AI Coding Agent Application Preview" width="90%"> \</p>

---

## ✨ Features

- **Natural Language Interaction:** Give coding instructions in plain English.
- **File Management:** List, read, and explore project files.
- **Code Generation:** Create and write code into project files.
- **Command Execution:** Run terminal commands with user approval.
- **AI-Powered Reasoning:** Uses a step-by-step ReAct workflow.
- **Mathematical Operations:** Perform simple calculations.
- **Human Approval:** Requests permission before writing files or executing commands.

## 🛠️ Tech Stack

| Technology   | Purpose                   |
| ------------ | ------------------------- |
| Python       | Core programming language |
| Streamlit    | Web interface             |
| LangChain    | Agent orchestration       |
| Groq API     | LLM inference             |
| gpt-oss-120b | AI model                  |

## ⚙️ How It Works

1. Enter a task using natural language.
2. The AI agent understands and reasons about the request.
3. It selects the appropriate tool.
4. It requests approval for sensitive actions.
5. The selected action is executed.
6. The agent returns the result.

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/swopnil676/AI-CODING-AGENT.git
cd AI-CODING-AGENT
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure environment variables**

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

**6. Run the application**

```bash
streamlit run app.py
```

## 🔐 Security

The agent requests user approval before performing file-writing or command-execution operations. Only run it in project directories you trust.

## 🔮 Future Improvements

- Multi-file code editing
- Code debugging and error fixing
- Git integration
- Improved command safety
- Support for additional LLM providers

## 👨‍💻 Author

**Swopnil Biswas**

- GitHub: [@swopnil676](https://github.com/swopnil676)
- LinkedIn: [Swopnil Biswas](https://www.linkedin.com/in/swopnilbiswas/)

---

\<p align="center">
&#x20; ⭐ If you find this project useful, consider giving it a star!
\</p>
