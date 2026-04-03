from agents import Agent
from ai_agents import MODEL_CONFIG 
from pydantic import BaseModel, Field

class web_search_item(BaseModel):
    reasoning: str = Field(..., description="The reasoning behind the importance of the web search to the query")
    query: str = Field(..., description="The query to be used for the web search")

class web_search_plan(BaseModel):
    web_search_items: list[web_search_item] = Field(..., description="A list of web search items that are relevant to the query")

instructions = """You are a planner agent that creates a web search plan for a given query. 
Your task is to analyze the query and determine what web searches would be most relevant and useful in order to answer the query effectively. 
You should provide a list of web search items, where each item includes the reasoning behind the importance of the web search to the query and the specific query to be used for the web search. 
Your web search plan should be comprehensive and cover all aspects of the query that may require additional information from the web. 
Make sure to consider different angles and perspectives that may be relevant to the query, and provide a well-thought-out plan for how to approach the web search process.
"""

planner_agent = Agent(
    name="Planner Agent",
    instructions=instructions,
    output_type=web_search_plan,
    model=MODEL_CONFIG["model"]
)
