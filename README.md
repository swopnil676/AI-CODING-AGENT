# 🤖 AI Coding Agent

An intelligent **AI-powered Coding Agent** built using Python and Streamlit. It converts plain-English instructions into actions within your project folder using **LangChain and Groq's `gpt-oss-120b` model**. The agent can manage files, generate code, execute commands, and perform calculations through a step-by-step ReAct workflow.

---

## 📸 Application Preview

<img width="1776" height="882" alt="image" src="https://github.com/user-attachments/assets/ed51a070-ab7d-41ac-a23e-f384cfdf363b" />

---

## 🚀 Live Application

🔗 **Live Demo:** [AI Coding Agent](https://ai-coding-agent-akzewibnrn2xgxpvxlffw6.streamlit.app/)

💻 **GitHub Repository:** [AI-CODING-AGENT](https://github.com/swopnil676/AI-CODING-AGENT)

---

## ✨ Features

- 🤖 **Natural Language Interaction:** Give coding instructions in plain English.
- 📂 **File Management:** List, read, and explore files in your project folder.
- 💻 **Code Generation:** Generate and write code into project files.
- ⚡ **Command Execution:** Execute terminal commands with user approval.
- 🧠 **AI-Powered Reasoning:** Uses a step-by-step ReAct workflow.
- 🧮 **Mathematical Operations:** Perform simple calculations.
- 🔐 **Human Approval:** Requests permission before writing files or executing commands.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and user interface |
| LangChain | Agent orchestration and tool integration |
| Groq API | LLM inference |
| gpt-oss-120b | AI language model |

## ⚙️ How It Works

1. The user enters a task using natural language.
2. The AI agent understands and reasons about the request.
3. It selects the appropriate tool to perform the task.
4. It requests user approval for sensitive operations.
5. The selected action is executed.
6. The agent returns the result to the user.

## 📂 Project Structure

```text
AI-CODING-AGENT/
│
├── .vscode/
│
├── Agents(initial)/
│
├── agents/
│   ├── agent.py
│   └── react_agent.py
│
├── .gitattributes
├── .gitignore
├── README.md
├── app.py
├── example.txt
└── requirements.txt
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/swopnil676/AI-CODING-AGENT.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-CODING-AGENT
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 🔐 Security

- The agent requests user approval before writing files or executing commands.
- Keep your Groq API key private.
- Never upload your `.env` file or expose API credentials on GitHub.
- Only run the agent in project directories you trust.

## 🎯 Future Improvements

- 📝 Multi-file code editing.
- 🐛 Automated code debugging and error fixing.
- 🔄 Git and GitHub integration.
- 🧪 Automated code testing.
- 🔒 Improved command execution safety.
- 🤖 Support for additional LLM providers.

## 👨‍💻 Author

**Swopnil Biswas**

- GitHub: [@swopnil676](https://github.com/swopnil676)
- LinkedIn: [Swopnil Biswas](https://www.linkedin.com/in/swopnilbiswas/)

---

<div align="center">

### ⭐ If you like this project, consider giving it a star!

**Built with ❤️ using Python, LangChain, and Streamlit**

</div>
