# First langchain-App

# from langchain_ollama import ChatOllama
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import PromptTemplate
# from dotenv import load_dotenv

# load_dotenv()


# def main():
#     print("Hello form langchain-course")
#     information = """
#     Muhammad[a] (c. 570 CE – 8 June 632 CE)[b] was an Arab religious, military, and political leader, and the founder of Islam.[c] According to Islam, he was the final prophet of God who was divinely inspired to preach and confirm the monotheistic teachings of Adam, Noah, Abraham, Moses, Jesus, and other prophets in Islam. He is believed by Muslims to be the Seal of the Prophets, and along with the Quran, his teachings and normative examples form the basis for Islamic religious belief.

# According to the traditional account,[1][2][3] Muhammad was born in Mecca to the aristocratic Banu Hashim clan of the Quraysh. He was the son of Abdullah ibn Abd al-Muttalib and Amina bint Wahb. His father, Abdullah, the son of tribal leader Abd al-Muttalib ibn Hashim, died around the time Muhammad was born. His mother Amina died when he was six, leaving Muhammad an orphan. He was raised under the care of his grandfather, Abd al-Muttalib, and paternal uncle, Abu Talib. In later years, he would periodically seclude himself in a mountain cave named Hira for several nights of prayer. When he was 40, in c. 610, Muhammad reported being visited by the Angel Gabriel in the cave and receiving his first revelation from God. In 613,[4] Muhammad started preaching these revelations publicly,[5] proclaiming that "God is One", that complete "submission" (Islām) to God (Allāh) is the right way of life (dīn),[6] and that he was a prophet and messenger of God, similar to other prophets in Islam.
#     """

#     summary_template = """
#     Based on the following information about a person,
#     generate:

#     1. A short summary.
#     2. Two basic interesting facts about them.

#     Information: {information}
#     """

#     summary_prompt_template = PromptTemplate(
#         input_variables=["information"],
#         template=summary_template
#     )

#     llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
#     # llm = ChatOllama(temperature=0,model="qwen2.5:1.5b")

#     chain = summary_prompt_template | llm

#     response = chain.invoke({
#         "information": information
#     })

#     print(response.text)


# if __name__ == "__main__":
#     main()



#project/search-agent

from typing import List
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch

class Source(BaseModel):
    """Schema for a source used by the agent"""

    url:str = Field(description="The URL of the source")

class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer:str = Field(description="The agent's answer to the query")
    sources: List[Source] = Field(default_factory=list, description="List of sources used to generate the answer")

#Instance of an llm.
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
# llm = ChatOllama(model="qwen2.5:3b")
tools = [TavilySearch()]
agent = create_agent(model=llm,tools=tools,response_format=AgentResponse)


def main():
    print("Hello from langchain course!")
    result = agent.invoke({"messages":HumanMessage(content="search for 5 job postings for an ai engineer using langchain in the bay area on linkedin and list their details")})
    print(result)


if __name__=="__main__":
    main()
