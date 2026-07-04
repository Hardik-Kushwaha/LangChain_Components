from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=0)
str_parser = StrOutputParser()
system_prompt = 'Write the explanation at the end'

prompt_temp = PromptTemplate(
    template = "Write a joke on {topic} within 5 lines {system_prompt}",
    input_variables = ['topic'],
    partial_variables={'system_prompt': system_prompt}
)

chain = prompt_temp | model | str_parser
result = chain.invoke({"topic": "life"})

print(result)

del model
del chain