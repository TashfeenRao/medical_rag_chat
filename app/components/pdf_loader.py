import os
from app.common.logger import get_logger
from app.common.custom_exception import CustomException
logger = get_logger(__name__)
from app.config.config import DATA_PATH, CHUNK_SIZE, CHUNK_OVERLAP
from langchain.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter


def load_pdfs_from_directory(directory_path: str = DATA_PATH):
    if not os.path.exists(directory_path):
        raise CustomException(f"The directory {directory_path} does not exist.")
    try:
        logger.info(f"Loading PDFs from directory: {directory_path}")

        loader = DirectoryLoader(directory_path, glob='**/*.pdf', loader_cls=PyPDFLoader)
        documents = loader.load()
        logger.info(f"Loaded {len(documents)} documents from {directory_path}")
        return documents
    except Exception as e:

        logger.error(f"Error loading PDFs from directory: {e}")
        raise CustomException("Failed to load PDFs from directory.", e)



def split_documents(documents):
    try:
        logger.info("Splitting documents into chunks.")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )
        split_docs = text_splitter.split_documents(documents)
        logger.info(f"Split documents into {len(split_docs)} chunks.")
        return split_docs
    except Exception as e:
        logger.error(f"Error splitting documents: {e}")
        raise CustomException("Failed to split documents.", e)