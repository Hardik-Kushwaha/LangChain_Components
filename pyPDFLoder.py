from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('./Regretting_You.pdf')
docs = loader.lazy_load()

i = 0
for doc in docs:
    if i == 15: 
        print(doc)
        break 
    i += 1