# Mistral City Assistant Agent

An intelligent, terminal-based AI agent built with LangChain and Mistral. This agent leverages external tools to fetch real-time weather and news for specific cities, featuring a human-in-the-loop middleware for execution approval.

## 🚀 Features
* **Tool Calling:** Integrates with OpenWeather API and Tavily Search API.
* **Human-in-the-Loop (HITL):** Custom middleware requires user permission before executing external API calls.
* **Conversational Memory:** Maintains context throughout the terminal session.
* **Modular Design:** Clean separation of concerns between agent logic, tools, and middleware.

## 🛠️ Tech Stack
* **LLM:** Mistral (via `langchain-mistralai`)
* **Orchestration:** LangChain
* **APIs:** OpenWeather, Tavily Search
* **Environment:** Python 3.10+
