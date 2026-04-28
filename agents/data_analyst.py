
import os
print("ANALYST TEMP RAW:", os.getenv("ANALYST_AGENT_TEMPERATURE"))
from crewai import Agent, LLM
from crewai_tools import FileReadTool


# LLM configurations - Agent specific config
model = os.getenv("ANALYST_AGENT_LLM", "groq/llama-3.3-70b-versatile")
temp_raw = os.getenv("ANALYST_AGENT_TEMPERATURE", 0.7)
print("DEBUG TEMP:", temp_raw)

temperature = float(temp_raw) if temp_raw is not None else 0.7

llm = LLM(
    model=model,
    temperature=temperature
)

data_analyst_agent = Agent(
    role="Data Analyst",
    goal="Analyze gathered information to extract key insights, patterns, and conclusions",
    backstory = (
                "You are a skilled data analyst with expertise in synthesizing complex "
                "information into actionable insights. You excel at identifying patterns, trends, "
                "and key findings from research data."
            ),
    llm=llm,
    tools=[FileReadTool()],
    verbose=True,
)
