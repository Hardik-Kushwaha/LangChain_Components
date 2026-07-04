from langchain_community.tools import ShellTool

shell_tool = ShellTool()
print(shell_tool.invoke('cat sample_text.txt'))