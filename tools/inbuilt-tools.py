import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.tools import FunctionTool
from autogen_core.models import ModelInfo
import os 
from dotenv import load_dotenv
from autogen_agentchat.messages import TextMessage
from autogen_core import CancellationToken

from autogen_ext.tools.http import HttpTool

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

schema = {

}