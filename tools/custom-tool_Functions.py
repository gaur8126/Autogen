import asyncio
from codecs import StreamReader
from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_core.tools import FunctionTool
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_core.models import ModelInfo
from dotenv import load_dotenv
from autogen_agentchat.ui import Console
import os 

load_dotenv()

model_client = OpenAIChatCompletionClient(
    model="gemini-3-flash-preview",
    model_info=ModelInfo(
        vision=True, 
        function_calling=True, 
        json_output=True,
        family="unknown",
        structured_output=True
    ),

    api_key=os.getenv("GOOGLE_API_KEY")
)


def reverse_string(text: str) -> str:
    """
    Docstring for reverse_string
    
    input: str
    output: str

    The reversed string is returned 
    """

    return text[::-1]

# async def fetch_webpage()

reverse_tool = FunctionTool(reverse_string, description='A tool to reverse a string')


agent = AssistantAgent(
    name="ReverseAgent",
    model_client=model_client,
    system_message="You ara a helpful assistant that can reverse text using the reverse_string tool",
    tools=[reverse_tool],
    reflect_on_tool_use=False
)

# Define Task
task = "Reverse the text 'Hello, How are you?'"


# run the agent 

async def main():

    result = await agent.run(task=task)

    print(f"Agent Response: {result.messages[-1].content}")



if __name__ == "__main__":
    asyncio.run(main())
    

