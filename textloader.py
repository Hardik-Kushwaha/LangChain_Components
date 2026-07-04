from langchain_community.document_loaders import TextLoader

loader = TextLoader('./sample_text.txt')
docs = loader.load()

print(docs)