from langchain_faiss import FAISS
from langchain_community.document_loaders import TextLoader
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv() 

loader = TextLoader('./sample_text.txt')
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=30
)
docs = text_splitter.split_documents(docs)
print(docs)
# embedding_model = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')
# vector_store = Chroma(
#     embedding_function=embedding_model,
#     persist_directory='chroma-db',
#     collection_name='sample_vs'
# )

