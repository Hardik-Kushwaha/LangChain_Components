from langchain_core.tools import BaseTool,tool
from langchain_community.tools import DuckDuckGoSearchRun, ShellTool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

search_tool = DuckDuckGoSearchRun()
model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
parser = StrOutputParser()

prompt = PromptTemplate(
    template = 'Answer the user query based on the provided context and the context is insufficient to answer that say I don\'t Know \nUser Query: {query}\nContext: {context}',
    input_variables=['query','context']
)

chain = RunnableParallel({
    'query': RunnablePassthrough(),
    'context': search_tool
})
chain = chain | prompt | model | parser

query = 'Who win ipl 2026 title'
result = chain.invoke({'query':query})
print(result)
