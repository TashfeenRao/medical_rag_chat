import os

hf_token = os.environ.get('HF_TOKEN')
huggingfacehub_api_token = os.environ.get('HUGGINGFACEHUB_API_TOKEN')

HUGGING_FACE_REPO_ID = 'mistralai/Mistral-7B-Instruct-v0.3'
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
DATA_PATH = 'data/'
DB_FAISS_PATH = 'vectorstore/db_faiss'
