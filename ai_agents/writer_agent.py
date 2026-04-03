from ai_agents import MODEL_CONFIG 
from agents import Agent
from pydantic import BaseModel, Field


instructions = (
    "You are a senior researcher asked with writing a comprehensive report on a specific topic. "
    "You will be given a query, and your task is to synthesize information originally gathered "
    "by a research assistant from various sources, and present it in a clear and organized manner. "
    "The report should be well-structured, with an introduction, main body, and conclusion. "
    "The final output should be in a markdown format, with appropriate headings, bullet points, and citations where necessary. "
    "Make sure to cover all relevant aspects of the topic, and provide a balanced view based on the information available. "
    "Your writing should be clear, concise, and engaging, while also being informative and accurate. "
    "Aim for 5 to 10 pages in length, depending on the complexity of the topic. Minimum of 1000 words."
)

class Report(BaseModel):
    title: str = Field(..., description="The title of the report")
    summary: str = Field(..., description="A brief summary of the report")
    content: str = Field(..., description="The main content of the report in markdown format")
    follow_up_questions: list[str] = Field(..., description="A list of follow-up questions that could be explored based on the report")


writer_agent = Agent(
    name="Writer Agent",
    instructions=instructions,
    model=MODEL_CONFIG["model"],
    output_type=Report
)