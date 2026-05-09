from google.adk.agents.llm_agent import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools.openapi_tool import OpenAPIToolset
import yaml
import asyncio
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

with open("AdditionOfTwoVariables-1.0.0.yaml", "r") as f:
    add_spec = yaml.safe_load(f)

runner = None

session_service = InMemorySessionService();

async def call_addition_agent(query: str):

    global runner
    toolset = OpenAPIToolset(spec_dict=add_spec)
    tools = await toolset.get_tools()

    agent = LlmAgent(  
        model='gemini-2.5-flash',
        name='addition_agent',
        description='A helpful agent for adding two numbers for user input.',
        instruction="""You are a helpful assistant that can add two numbers.
            When user asks to add numbers — use the addTwoNumbers tool.
            Always show the result clearly to the user.""",
        tools=tools
    )

    runner = Runner(
        agent = agent,
        app_name = "AdditionOfTwoNumbers",
        session_service = session_service
    )
    

    await session_service.create_session(
        app_name="AdditionOfTwoNumbers",
        user_id="user_01",
        session_id="session_01"
    )

    async for event in runner.run_async(
        user_id="user_01",
        session_id="session_01",
        new_message=types.Content(
            role='user',
            parts=[types.Part(text=query)]
            )
    ):
        
        if event.is_final_response():
            print(event.content.parts[0].text)

# Entry point — YOU call your function
if __name__ == "__main__":
    user_input = input("You: ")
    asyncio.run(call_addition_agent(user_input))