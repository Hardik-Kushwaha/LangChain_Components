from langchain_community.document_loaders import CSVLoader

loader = CSVLoader('./sample_csv.csv')
docs = loader.lazy_load() 

for doc in docs: print(doc.page_content)