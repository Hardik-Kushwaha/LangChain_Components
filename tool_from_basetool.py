from langchain_core.tools import BaseTool
from pydantic import BaseModel,Field
from typing import Type 
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

class MultiplySchema(BaseModel):
    a: int = Field(description='The first number')
    b: int = Field(description='The secord number')

class Multiply(BaseTool):
    name: str = "multiply"
    description: str = "This tool is used to multiply two numbers"
    args_schema: Type[BaseTool] = MultiplySchema
    def _run(self,a: int, b: int) -> int: return a*b 

tool = Multiply()
print(tool.invoke({'a':2,'b':3}))
print(tool.name, tool.description, tool.args_schema)

llm_with_tools = ChatGoogleGenerativeAI(model='gemini-2.5-flash').bind_tools([tool])
result = llm_with_tools.invoke('How many time 2 by 2 is')
print(result.content)
print(result.tool_calls)