from unittest import result
from typing import List
from pydantic import BaseModel,Field
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from pprint import pprint

load_dotenv()

# @tool
# def search(query: str) -> str:
#     """ Tool that searches the internet
#     Args:
#         query : The query to search for
#     Returns:
#         The search result
#     """
#     print(f"Searching for {query}")
#     return tavily.search(query)

class Source(BaseModel):
    """Schema for a source used by the agent"""
    url: str = Field(description="Source URL")

class AgentResponse(BaseModel):
    """Scheme for the agent response"""
    answer:str = Field(description="The agent's answer to the query")
    sources:List[Source] = Field(default_factory=list,description="A list of sources used by the agent to generate the answer")

llm = ChatOpenAI(model = "gpt-5.4-mini")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools,response_format=AgentResponse)

def main():
    print("Hello from lang-chain-maitu!")
    result = agent.invoke({"messages":HumanMessage(content="Search me 3 job postings for AI/ML Engineer with Langchain as one of the skills, in the area of Hyderabad, India in LinkedIn. Also,give me the details.")})
    pprint(result)

if __name__ == "__main__":
    main()
