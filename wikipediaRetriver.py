from langchain_community.retrievers import WikipediaRetriever
import wikipedia

wikipedia.set_user_agent("LangChainExplorationBot/1.0 (hardik@example.com)")
retriever = WikipediaRetriever(top_k_results=3, lang='en')
result = retriever.invoke("Who is OSHO")

for res in result: print(res.page_content, end='\n\n')

