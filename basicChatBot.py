from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatMessagePromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv() 

llm = HuggingFaceEndpoint(
    repo_id='meta-llama/Llama-3.1-8B-Instruct',
    task='text-generation',
)
model = ChatHuggingFace(llm=llm)
str_parser = StrOutputParser()

chat_history = [SystemMessage(content='You are a chatbot which respond in rhymes to the user queries in 2-3 lines in hindi/urdu but uses latin script only')]

while True:
    query = input('User: ')
    if query == 'exit': break 
    chat_history.append(HumanMessage(content=query))
    # print('User: ', query)
    response = (model | str_parser).invoke(chat_history)
    print('AI: ', response)
    chat_history.append(AIMessage(response))

# del model