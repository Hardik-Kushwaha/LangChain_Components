from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnablePassthrough,RunnableLambda,RunnableBranch,RunnableSequence
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model = 'gemini-3.5-flash')
strParser = StrOutputParser()

prompt_temp = PromptTemplate(
    template = 'Explain {topic} using different analogies so that it is easy to understand',
    input_variables= ['topic']
)

prompt2 = PromptTemplate(
    template = 'Summarize the {text} within 100 words',
    input_variables=['text']
)

parallel_chain = RunnableParallel({
    'original': RunnablePassthrough(),
    'word_count': RunnableLambda(lambda text: len(text.split()))
})

conditional_chain = RunnableBranch(
    (
        (lambda x: x['word_count'] < 100), 
        RunnableLambda(lambda x: x['original'])
    ),
    RunnableSequence(RunnableLambda(lambda x: {'text': x['original']}) , prompt2, model, strParser)
)

chain = prompt_temp | model | strParser | parallel_chain | conditional_chain
result = chain.invoke({'topic': 'Black Hole'})

print(result)
chain.get_graph().print_ascii()