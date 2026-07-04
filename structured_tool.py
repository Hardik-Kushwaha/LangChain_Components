from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

def multiply(a: int, b: int) -> int:  return a*b 

class MultiplySchema(BaseModel):
    a: int = Field(description='This is the first number')
    b: int = Field(description='This is the second number')

MultiplyTool = StructuredTool.from_function(
    func=multiply,
    name = 'Multiply',
    description ='This tool multiplies two numbers',
    args_schema =MultiplySchema
)
print(MultiplyTool.invoke({'a':3,'b':4}))

print(MultiplyTool.get_input_jsonschema())
print(MultiplyTool.get_output_jsonschema())

model_with_tools = ChatGoogleGenerativeAI(model='gemini-3.5-flash').bind_tools([MultiplyTool])

result = model_with_tools.invoke('Whats the product of 231 and 42332')
print(result)
print(result.tool_calls)