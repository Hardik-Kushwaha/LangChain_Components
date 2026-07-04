from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

loader = TextLoader('./sample_text.txt')
docs = loader.load()
text = docs[0].page_content

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=30
)

# result = text_splitter.split_documents(docs)
result1 = text_splitter.split_text(text)

print(result1)