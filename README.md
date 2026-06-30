# 🎓 CourseFinder Agent — AI-Powered Learning Roadmap & Course Discovery

> **An intelligent AI agent that builds personalized learning roadmaps and discovers free YouTube courses for any topic — powered by LangChain, NVIDIA NIM, and Gradio.**

---

## 📌 Problem Statement

Learning a new skill is overwhelming. There are thousands of courses, tutorials, and guides scattered across the internet. Beginners often waste hours searching for the *right* resources in the *right* order.

**CourseFinder Agent solves this** by combining the reasoning power of a large language model (LLM) with real-time web search and YouTube discovery — all wrapped in a simple, browser-based interface.

---

## 🚀 What It Does

When you ask the agent a question like *"I want to learn Machine Learning from scratch"*, it:

1. **Researches a structured learning roadmap** — searches the web using Tavily to find step-by-step guides, skill milestones, and syllabus outlines.
2. **Finds free YouTube courses** — queries the YouTube Data API to surface the best free full-length tutorials and playlists.
3. **Presents a combined plan** — the AI agent reasons over both results and delivers a clean, organized response with a roadmap + recommended videos.
4. **Remembers your conversation** — thanks to built-in memory, you can ask follow-up questions like *"Now show me the advanced topics"* and the agent keeps context.

---

## 🏗️ Architecture & How It Works

```
┌─────────────────────────────────────────────────────┐
│                   User (Browser)                    │
│              Gradio Web Interface                   │
└──────────────────────┬──────────────────────────────┘
                       │ User Query
                       ▼
┌──────────────────────────────────────────────────────┐
│                  LangChain Agent                     │
│     (Powered by NVIDIA NIM — GPT-OSS-120B model)     │
│                                                      │
│  The agent THINKS about the query and DECIDES which  │
│  tool(s) to call. It may call one, both, or neither. │
└──────┬───────────────────────────────────┬───────────┘
       │                                   │
       ▼                                   ▼
┌──────────────┐                 ┌──────────────────┐
│  Tool 1:     │                 │  Tool 2:         │
│  Tavily Web  │                 │  YouTube Data    │
│  Search      │                 │  API Search      │
│              │                 │                  │
│ Finds        │                 │ Finds free       │
│ roadmaps &   │                 │ video courses    │
│ guides       │                 │ & tutorials      │
└──────────────┘                 └──────────────────┘
       │                                   │
       └───────────────┬───────────────────┘
                       │ Combined Results
                       ▼
┌──────────────────────────────────────────────────────┐
│           Agent Response (with Memory)               │
│  Formatted roadmap + YouTube links returned to user  │
└──────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core programming language |
| **LangChain** | Framework for building the AI agent with tool-calling capabilities |
| **LangGraph** | Provides the agent runtime with built-in memory and checkpointing |
| **NVIDIA NIM** | Hosts the `openai/gpt-oss-120b` large language model used for reasoning |
| **Tavily Search API** | Real-time web search engine optimized for AI agents |
| **YouTube Data API v3** | Google's official API to search and retrieve YouTube video metadata |
| **Gradio** | Builds the interactive web-based user interface |
| **python-dotenv** | Loads API keys securely from a `.env` file |

---

## 📂 Project Structure

```
CourseFinder Agent with Memory/
│
├── app.py          # Main application — agent logic, tools, and Gradio UI
├── .env            # Environment variables (API keys — never commit this!)
├── .venv/          # Python virtual environment (auto-generated)
└── README.md       # You are here!
```

---

## ⚙️ Setup & Installation

### Prerequisites

- **Python 3.10+** installed on your machine
- API keys for the following services (all have free tiers):
  - [NVIDIA NIM](https://build.nvidia.com/) — for the LLM
  - [Tavily](https://tavily.com/) — for web search
  - [YouTube Data API](https://console.cloud.google.com/) — for YouTube search

### Step 1: Clone the Repository

```bash
git clone https://github.com/dilliprasad570-cpu/COURSE_FINDER_AGENT.git
cd COURSE_FINDER_AGENT
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

- **Windows:**
  ```bash
  .venv\Scripts\activate
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### Step 3: Install Dependencies

```bash
pip install langchain langchain-nvidia-ai-endpoints langchain-tavily langgraph python-dotenv gradio requests
```

### Step 4: Configure Your API Keys

Create a `.env` file in the project root and add your keys:

```env
NVIDIA_API_KEY=your_nvidia_api_key_here
TAVILY_API=your_tavily_api_key_here
YOUTUBE_API_KEY=your_youtube_api_key_here
```

> ⚠️ **Important:** Never share or commit your `.env` file. Add it to `.gitignore`.

### Step 5: Run the Application

```bash
python app.py
```

The Gradio web interface will launch and display a local URL (usually `http://127.0.0.1:7860`). Open it in your browser, type your question, and let the agent do the work!

---

## 💡 Example Usage

| You Ask | The Agent Does |
|---|---|
| *"I want to learn Python from zero"* | Builds a beginner-to-advanced Python roadmap + finds top free YouTube Python courses |
| *"Give me a roadmap for Data Science"* | Outlines skills like statistics, pandas, ML, and deep learning in order + links to courses |
| *"Now show me just the machine learning part"* | Remembers the previous conversation and drills down into ML specifically |
| *"Find me free React.js tutorials"* | Searches YouTube for the best free React full courses |

---

## 🔑 Key Features

- **🤖 Agentic AI** — The agent autonomously decides *which* tools to call and *when*, based on your question.
- **🧠 Conversation Memory** — Ask follow-up questions naturally. The agent remembers what you discussed earlier in the session.
- **🔍 Real-Time Web Search** — Uses Tavily's advanced search to find the most up-to-date roadmaps and guides.
- **🎬 YouTube Integration** — Directly queries YouTube's official API to return real video links (not hallucinated URLs).
- **🌐 Web Interface** — No command-line knowledge needed. Just open the browser and start chatting.

---

## 🧠 Concepts Demonstrated (For Recruiters & Hiring Managers)

This project demonstrates proficiency in:

| Skill | How It's Used |
|---|---|
| **AI Agent Development** | Built a multi-tool reasoning agent using LangChain's `create_agent` with autonomous tool selection |
| **LLM Integration** | Connected to NVIDIA NIM's hosted `gpt-oss-120b` model via the `langchain-nvidia-ai-endpoints` SDK |
| **Tool-Use / Function Calling** | Defined custom Python tools with proper docstrings so the LLM can understand when and how to call them |
| **API Integration** | Integrated two external APIs (Tavily Search + YouTube Data API v3) with proper error handling |
| **State Management** | Implemented conversation memory using LangGraph's `InMemorySaver` checkpointer |
| **Environment Security** | Managed secrets via `.env` files using `python-dotenv` — no hardcoded API keys |
| **UI/UX Development** | Created a clean, user-friendly web interface with Gradio |
| **Clean Code Practices** | Well-structured, heavily commented, and modular codebase |

---

## 🐛 Troubleshooting

| Issue | Solution |
|---|---|
| `ModuleNotFoundError` | Make sure your virtual environment is activated and all packages are installed |
| `UserWarning: An API key is required` | Check that your `NVIDIA_API_KEY` is set correctly in the `.env` file |
| `YouTube API request failed with status code 403` | Your YouTube API key may have hit its daily quota or is not enabled — check the [Google Cloud Console](https://console.cloud.google.com/) |
| Gradio doesn't open in browser | Manually navigate to `http://127.0.0.1:7860` |

---

