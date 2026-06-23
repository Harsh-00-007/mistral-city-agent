import os
from dotenv import load_dotenv
from rich import print

from langchain_mistralai import ChatMistralAI
from langchain.agents import create_agent 
from langchain_core.messages import HumanMessage

# Import from your modularized files
from tools import get_weather, get_news
from middleware import human_approval

load_dotenv()

# Initialize LLM
llm = ChatMistralAI(model="mistral-small-2506")

# The create_agent function automatically binds your tools under the hood
agent = create_agent(
    llm,
    tools=[get_weather, get_news],
    system_prompt="You are a helpful city assistant.",
    middleware=[human_approval]
)

print("City Agent | type exit to quit")

# Initialize an empty list to act as the agent's memory
messages = []

while True:
    user_input = input("You : ")
    if user_input.lower() == "exit":
        break 
        
    # Append the new user input as a proper LangChain object
    messages.append(HumanMessage(content=user_input))
    
    # Pass the full history instead of just the newest prompt
    result = agent.invoke({
        "messages": messages
    })

    # Result['messages'] contains the entire updated conversation 
    # (including the bot's response and any background tool calls).
    # We overwrite our local memory so the bot Remembers it on the next loop.
    messages = result['messages']

    # The AI's final answer is always the very last message in the array
    print("Bot : ", messages[-1].content)