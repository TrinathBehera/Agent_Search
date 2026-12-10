import pandas as pd
from langchain.agents import create_agent
from langchain_core.messages import ToolMessage
import langchain
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from .Tools import Multiple_Tools as MT
from dotenv import load_dotenv
import json
load_dotenv()

Model=ChatGroq(
    model='openai/gpt-oss-120b',
    temperature=0.5
)
def agent_calling(prompts:str):
    agent=create_agent(
    model=Model,
    tools=[MT.Search_Tickets,MT.Find_Unsolved_Tickets],
    system_prompt="You are a helpful assistant. Be concise and accurate."
    )
    response=agent.invoke({"messages": [{"role": "user", "content": prompts}]})

    is_tool_called = any(
        getattr(msg, "tool_calls", None) for msg in response["messages"]
    )

    if is_tool_called:
        tool_result = next(
        msg.content
        for msg in response["messages"]
        if isinstance(msg, ToolMessage)
        )
        result_json = json.loads(tool_result)
        return result_json 
    else:
        return response["messages"][-1].content
    