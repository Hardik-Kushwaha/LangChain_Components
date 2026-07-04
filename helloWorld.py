from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')    
result = model.invoke('Who is Inej and Nina, dont use external tools or search answer only based on your parametric knowledge')

# llm = HuggingFaceEndpoint(
#     repo_id = 'TinyLlama/TinyLlama-1.1B-Chat-v1.0',
#     task = 'text-generation'
# )
# hfmodel = ChatHuggingFace(llm=llm )
# result = hfmodel.invoke('What is the capital of Paris')
print(result.content)
del model