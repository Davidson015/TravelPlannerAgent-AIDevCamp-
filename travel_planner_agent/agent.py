# pyrefly: ignore [missing-import]
from google.adk.agents.llm_agent import Agent
# pyrefly: ignore [missing-import]
from google.adk.tools import google_search
# from datetime import datetime

# def now() -> dict:
#     """Returns the current date and time."""
#     my_datetime = datetime.now()
#     return {
#         "status": "success",
#         "current_time": str(my_datetime)
#     }

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user\'s travel planning needs.',
    instruction=(
        "You are a helpful travel assistant. "
        "You can help with general travel advice based on your knowledge."
    ),
    # tools=[now],
    tools=[google_search],
)
