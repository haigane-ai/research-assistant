# Research Assistant — Multi-Agent System

A production-ready multi-agent research assistant built with **LangGraph**, **LangChain**, and **OpenAI GPT-4o**. Given any topic, the system automatically assembles a team of AI analyst personas, conducts parallel in-depth interviews sourced from the web and Wikipedia, and synthesizes everything into a polished, fully-cited research report.

---

## How It Works

```
Topic Input
    │
    ▼
┌─────────────────┐
│ Create Analysts │  ← GPT-4o generates analyst personas
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Human Feedback  │  ← Review & refine analysts (Human-in-the-Loop)
└────────┬────────┘
         │
         ▼ (parallel via Send API)
┌──────────────────────────────────────────────┐
│              Conduct Interviews              │
│                                              │
│  Ask Question → Search Web + Wikipedia      │
│       → Generate Answer → Repeat            │
│       → Save Interview → Write Section      │
└──────────────────────────────────────────────┘
         │
         ▼ (parallel)
┌─────────────────────────────────────────────┐
│   Write Report  |  Introduction  |  Conclusion │
└─────────────────────────────────────────────┘
         │
         ▼
┌─────────────────┐
│ Finalize Report │  ← Full markdown report with citations
└─────────────────┘
```

---

## Features

- **Multi-agent architecture** — each analyst runs as an independent sub-graph
- **Human-in-the-loop** — review and refine analyst personas before research begins
- **Parallel execution** — all interviews run simultaneously via the `Send()` API (map-reduce)
- **Multi-source research** — each interview searches the web (Tavily) and Wikipedia in parallel
- **Multi-turn interviews** — analysts ask follow-up questions to extract deeper insights
- **Structured output** — final report with introduction, insights, conclusion, and sources
- **LangGraph Studio** — full visual graph interface for monitoring and interacting with the agent

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| [LangGraph](https://github.com/langchain-ai/langgraph) | Agent orchestration & state management |
| [LangChain](https://github.com/langchain-ai/langchain) | LLM tooling & document loaders |
| [OpenAI GPT-4o](https://openai.com) | Core LLM for all reasoning |
| [Tavily](https://tavily.com) | Real-time web search |
| [Wikipedia](https://pypi.org/project/wikipedia/) | Reference knowledge retrieval |

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/research-assistant.git
cd research-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -e .
pip install langchain-openai langchain-community langchain-tavily wikipedia tavily-python
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Fill in your API keys in `.env`:

```env
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
LANGSMITH_API_KEY=...
LANGSMITH_PROJECT=research-assistant
```

### 5. Run with LangGraph Studio

```bash
langgraph dev
```

Open [http://localhost:2024](http://localhost:2024) in your browser.

---

## Usage

In LangGraph Studio, start the graph with:

```json
{
  "topic": "The impact of AI on digital marketing",
  "max_analysts": 3
}
```

The graph will pause at **Human Feedback** — review the generated analysts and optionally provide feedback like:

> *"Add someone with a startup founder perspective"*

When satisfied, resume the graph and it will run the full research pipeline automatically, producing a final markdown report with citations.

---

## Project Structure

```
my-agent/
├── src/
│   └── agent/
│       └── graph.py        # Main agent graph definition
├── langgraph.json           # LangGraph Studio config
├── pyproject.toml           # Project dependencies
├── .env.example             # Environment variable template
└── tests/                   # Unit tests
```

---

## License

MIT
