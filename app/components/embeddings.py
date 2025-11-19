from langchain_huggingface import HuggingFaceEmbeddings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

def get_embeddings_model():
    try:
        logger.info('Loading embeddings model')
        
        model = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
        
        logger.info('embeddings model loaded successfully')
        return model
    
    except Exception as e:
        logger.error(str(e))
        raise CustomException("Error occurred while loading embeddings model", e)