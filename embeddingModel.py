from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv

load_dotenv()

docs = ['Virat Kholi is known for its aggressive batting', 'Bumrah is known as yorker king', 'MSD is a great keeper batsman and is cool tempered',  'Sachin is called god of cricket']

model = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2',output_dimensionality=768)
hf_model = HuggingFaceEndpointEmbeddings(
    repo_id='google/embeddinggemma-300m',
    task='feature-extraction'
)
embeddings = model.embed_documents(docs)
# print(len(embeddings[0]), embeddings)

query = 'Who is god of football'
query_vector = hf_model.embed_query(query)
print(query_vector)
similarity = cosine_similarity([query_vector], embeddings)
print(similarity)