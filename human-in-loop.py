import asyncio
from codecs import StreamReader
from autogen_agentchat.agents import AssistantAgent, UserProxyAgent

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


assistant = AssistantAgent(
    name='assistant',
    description='You are a great assistant',
    model_client= model_client,
    system_message="You are a really helpful assistant who help on the task given"
)

user_agent = UserProxyAgent(
    name='UserProxy',
    description='A proxy agent that represnt a user',
    input_func= input

)

termination_condition = TextMentionTermination("APPROVE")

team = RoundRobinGroupChat(
    participants=[assistant,user_agent],
    termination_condition=termination_condition
)

stream = team.run_stream(task="Write a nice 4 line poem about India")

async def main():
    await Console(stream)


if __name__ == "__main__":
    asyncio.run(main())