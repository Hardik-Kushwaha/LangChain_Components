from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader('https://medium.com/@alejandro.itoaramendia/attention-is-all-you-need-a-complete-guide-to-transformers-8670a3f09d02')

docs = loader.load() 
print(docs)