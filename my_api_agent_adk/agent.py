from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.openapi_tool import OpenAPIToolset
from dotenv import load_dotenv
import yaml
import os

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "AdditionOfTwoVariables-1.0.0.yaml"), "r") as f:
    add_spec = yaml.safe_load(f)
toolset = OpenAPIToolset(spec_dict=add_spec)

root_agent = LlmAgent(
    model='gemini-2.5-flash',
    name='addition_agent',
    description='A helpful agent for adding two numbers.',
    instruction="""You are a helpful assistant that can add two numbers.
        When user asks to add numbers — use the addTwoNumbers tool.
        Always show the result clearly to the user.""",
    tools=[toolset]
)