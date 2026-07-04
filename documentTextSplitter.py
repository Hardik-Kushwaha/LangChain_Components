from langchain_text_splitters import RecursiveCharacterTextSplitter,Language
from langchain_community.document_loaders import PythonLoader

loader = PythonLoader('./Basic/helloWorld.py')
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter.from_language(
    language  =  Language.PYTHON,
    chunk_size=200,
    chunk_overlap=0
)
result = text_splitter.split_documents(docs)
for rs in result: print(rs,'\n\n','breaked at the point -------------')
