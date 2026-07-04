from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

template = PromptTemplate(
    template = "Explain {topic} in short from a {perspective} perspective in 5 lines",
    input_variables = ["topic","perspective"]
)

# Method 1

# prompt = template.format(**{"topic":"Black Hole", "perspective":"research"})
# prompt = template.format(topic="Black Hole", perspective="research")
# prompt = template.invoke({"topic":"Black Hole", "perspective":"research"})
# print(prompt)

# result = model.invoke(prompt)
# print(result.content)

# Method 2
chain = template | model 
result = chain.invoke({"topic":"Black Hole", "perspective":"research"})
print(result.content)

del model