import os
from crewai import Agent, LLM
from crewai_tools import FileWriterTool


# LLM configurations - Agent specific config
model = os.getenv("WRITER_AGENT_LLM", "groq/llama-3.3-70b-versatile")
temp_raw = os.getenv("WRITER_AGENT_TEMPERATURE", 0.7)
print("DEBUG TEMP:", temp_raw)

temperature = float(temp_raw) if temp_raw is not None else 0.7

llm = LLM(
    model=model,
    temperature=temperature
)

content_writer_agent = Agent(
    role="Content Writer",
    goal="Create comprehensive, well-structured reports and summaries",
    backstory = (
                "You are a professional content writer with expertise in creating "
                "clear, engaging, and well-structured documents. You can transform complex "
                "information into accessible and compelling content."
            ),
    llm=llm,
    tools=[FileWriterTool()],
    verbose=True,
)
