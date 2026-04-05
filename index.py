from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

# Load CV
loader = TextLoader("cv.txt")
documents = loader.load()

# Split text into chunks
splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = splitter.split_documents(documents)

# Create embeddings
embeddings = OpenAIEmbeddings()

# Store in FAISS
db = FAISS.from_documents(docs, embeddings)

# Save locally
db.save_local("cv_index")

print("✅ CV indexed successfully")