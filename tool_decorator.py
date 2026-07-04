from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

@tool
def multiply(a: int, b: int) -> int:
    '''It multiplies two number'''
    return a*b 

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash')
model_with_tools = model.bind_tools(multiply)

print(multiply.name ,multiply.description, multiply.args)
result = model_with_tools.invoke('multiply 181 by 432')
print(result)
print(result.tool_calls, type(result.tool_calls))