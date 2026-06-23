from langchain.agents.middleware import wrap_tool_call
from langchain_core.messages import ToolMessage

@wrap_tool_call
def human_approval(request, handler):
    """Ask for human approval before every tool call."""
    
    # NOTE FOR SCALING: Using input() is great for CLI scripts, 
    # but it will permanently block the server thread if deployed to a web app 
    # (like FastAPI or Streamlit). For a web frontend, this blocking function 
    # would be replaced by an async database flag or web socket event.
    
    tool_name = request.tool_call["name"]
    confirm = input(f"Agent wants to call '{tool_name}'. Approve? (yes/no): ")

    if confirm.lower() != "yes":
        return ToolMessage(
            content="Tool call denied by user.",
            tool_call_id=request.tool_call["id"]
        )

    return handler(request)