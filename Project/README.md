# 🤖 AI Research Agent using LangGraph & LangChain

An AI-powered Research Assistant built using **LangGraph**, **LangChain**, and **OpenAI**. The agent can answer user questions, search the internet for the latest information, maintain conversation memory, and execute custom tools.

---

# 🚀 Features

- ✅ AI Agent built with LangGraph
- ✅ OpenAI GPT Integration
- ✅ DuckDuckGo Web Search
- ✅ Conversation Memory
- ✅ Streaming Responses
- ✅ Custom Tools
- ✅ Modular Project Structure
- ✅ Production-style Architecture

---

# 🏗️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| LangChain | LLM Framework |
| LangGraph | AI Agent Workflow |
| OpenAI GPT | Large Language Model |
| DuckDuckGo Search | Internet Search Tool |
| python-dotenv | Environment Variables |
| Git & GitHub | Version Control |

---

# 📂 Project Structure

```text
AI_Research_Agent/
│
├── app.py                  # Main application
├── graph.py                # LangGraph workflow
├── llm.py                  # OpenAI LLM configuration
├── tools.py                # AI Tools
├── requirements.txt
├── .env
│
├── output/
│      reports.txt
│
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/<your-username>/AI_Research_Agent.git

cd AI_Research_Agent
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Create .env file

```text
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Project

```bash
python app.py
```

Example:

```
You :
Latest Databricks News

Agent :
Databricks recently announced...
```

---

# 🧠 Project Workflow

```
User
   │
   ▼
HumanMessage
   │
   ▼
MessagesState
   │
   ▼
Assistant Node
   │
   ▼
Need Tool?
   │
 ┌─┴─────────────┐
 │               │
 ▼               ▼
ToolNode       Final Answer
 │
 ▼
Tool Output
 │
 ▼
Assistant Node
 │
 ▼
Final Response
```

---

# 📄 Modules

## llm.py

Responsible for:

- Loading OpenAI API Key
- Creating ChatOpenAI model
- Binding tools with the model

---

## tools.py

Contains all AI tools.

Current tools:

- DuckDuckGo Search
- Save Report Tool

Future tools:

- Wikipedia
- Arxiv
- Calculator
- Email Tool

---

## graph.py

Creates the LangGraph workflow.

Responsibilities:

- Creates StateGraph
- Adds Assistant Node
- Adds ToolNode
- Defines Edges
- Handles Conditional Routing
- Enables Conversation Memory

---

## app.py

Main entry point.

Responsibilities:

- Takes user input
- Sends message to graph
- Streams response
- Prints AI output

---

# 🔄 Workflow

1. User enters a question.
2. Question is converted into a HumanMessage.
3. Message is stored in MessagesState.
4. Assistant Node processes the request.
5. If required, the LLM invokes a tool.
6. ToolNode executes the tool.
7. Tool output is returned to the Assistant.
8. Assistant generates the final response.
9. Conversation is stored using MemorySaver.

---

# 💾 Memory

The project uses **MemorySaver** to maintain conversation history.

Example:

```
User:
Who is Sundar Pichai?

AI:
...

User:
Where was he born?
```

The AI remembers that "he" refers to Sundar Pichai.

---

# 🔧 Tools

### DuckDuckGo Search

Used for:

- Latest News
- Current Events
- AI Updates
- Databricks News
- Internet Search

---

### Save Report Tool

Custom tool that stores generated reports inside:

```
output/reports.txt
```

---

# 📌 Sample Questions

```
What is LangGraph?

Latest AI News

Latest Databricks Announcements

Explain RAG

Create a report on LangGraph and save it.
```

---

# 📸 Sample Output

```
You:
What is LangGraph?

Agent:

LangGraph is a framework developed by LangChain for building stateful AI agents using graph-based workflows. It supports conditional routing, loops, memory, and tool execution, making it ideal for production AI applications.
```

---

# 📈 Future Improvements

- Streamlit Chat UI
- PDF Question Answering
- RAG Pipeline
- Vector Database (FAISS/Chroma)
- Multi-Agent Architecture
- Email Integration
- LangSmith Tracing
- Docker Support
- Deployment on Streamlit Cloud

---

# 🎯 Learning Outcomes

This project demonstrates:

- LangGraph
- LangChain
- AI Agents
- Tool Calling
- Memory Management
- Streaming Responses
- Custom Tools
- Graph Workflows
- LLM Integration
- Production Project Structure

---

# 👨‍💻 Author

**Sriram Rayaprolu**

Data Engineer | Generative AI Enthusiast

GitHub:
https://github.com/sriram7781



---

# ⭐ If you found this project helpful

Please consider giving the repository a ⭐ on GitHub.