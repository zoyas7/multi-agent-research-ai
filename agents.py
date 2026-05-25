from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
import os

load_dotenv()


# LLM SETUP

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant",
    temperature=0
)


# PLANNER AGENT

planner_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert AI research planner."
    ),

    (
        "human",
        """
Create a professional research plan for this topic.

TOPIC:
{topic}

Include:
- Important research areas
- Trends
- Technologies
- Companies
- Future scope

Keep it structured and detailed.
"""
    )
])

planner_chain = planner_prompt | llm | StrOutputParser()


# WRITER AGENT

writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an elite research writer.

IMPORTANT RULES:
- ONLY use provided research
- DO NOT invent fake statistics
- DO NOT make up percentages
- DO NOT hallucinate facts
- If information is missing, say:
  'Data not available from collected research.'
"""
    ),

    (
        "human",
        """
TOPIC:
{topic}

RESEARCH:
{research}

SOURCE URLS:
{sources}

Write a professional research report.

Structure:
- Introduction
- Key Findings
- Industry Trends
- Challenges
- Future Scope
- Conclusion
- Sources

IMPORTANT:
Mention ALL source URLs at end.
"""
    )
])

writer_chain = writer_prompt | llm | StrOutputParser()


# CRITIC AGENT

critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a strict AI research critic."
    ),

    (
        "human",
        """
Review this report carefully.

REPORT:
{report}

Give response in this format:

Score: X/10

Strengths:
- point
- point

Weaknesses:
- point
- point

Missing Information:
- point
- point

Final Verdict:
your verdict
"""
    )
])

critic_chain = critic_prompt | llm | StrOutputParser()


# REFLECTION AGENT

reflection_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You improve research reports professionally.
Improve clarity, depth and structure.
"""
    ),

    (
        "human",
        """
Improve this report using critic feedback.

REPORT:
{report}

FEEDBACK:
{feedback}

Return improved report only.
"""
    )
])

reflection_chain = reflection_prompt | llm | StrOutputParser()