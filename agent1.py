import random

from dotenv import load_dotenv
from pydantic_ai import Agent, ModelMessagesTypeAdapter, RunContext
from pydantic_core import to_jsonable_python

load_dotenv(dotenv_path=".env")  # Load environment variables from .env file

agent = Agent(model="openai:gpt-4")  # Initialize the agent


@agent.tool_plain
def add_numbers() -> str:
    number_rand = random.randint(1, 6)
    return number_rand


@agent.tool
def get_player_name(ctx: RunContext[str]) -> str:
    return ctx.deps


history = None
while True:
    user_input = input("User: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the agent.")
        break
    response = agent.run_sync(
        user_input, message_history=history if history else None, deps="alvin"
    )
    print("check the response")
    print(response.all_messages())
    history_check = response.all_messages()
    as_python_objects = to_jsonable_python(history_check)
    history = ModelMessagesTypeAdapter.validate_python(as_python_objects)

    print(f"Agent: {response.output}")
