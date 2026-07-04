from langchain_core.tools import BaseToolkit,BaseTool
from langchain_community.tools import DuckDuckGoSearchRun,ShellTool
from typing import List

class CustomTools(BaseToolkit):
    def get_tools(self) -> List[BaseTool]: return [DuckDuckGoSearchRun(),ShellTool()]

toolkit = CustomTools().get_tools()
print(toolkit)

search_tool = toolkit[0]
result = search_tool.invoke('Whats the currency exchange rate from usd to inr')
print(result)