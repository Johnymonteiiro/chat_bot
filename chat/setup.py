import os

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.chat_models.openai import ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain.retrievers import ParentDocumentRetriever
from langchain.storage import InMemoryStore


# Configuração da chave da API do OpenAI (Sua chave de API do OpenAI)
OPENAI_API_KEY = ""

class ChatSetup:
    def __init__(self):

        # Configurar variáveis de ambiente
        os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
    
    def setup_models(self):
        self.embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        self.llm_model = ChatOpenAI(
            temperature=0.5, 
            model_name="gpt-3.5-turbo", 
            max_tokens=500
        )
        return self.embeddings, self.llm_model


class LoadDocuments:
    def __init__(self, embeddings):
        self.embeddings = embeddings
        self.pages = None
        self.parent_chain_retrival = None
    
    def load_documents(self):
        document_path = "doc/manual.pdf"
        loader = PyPDFLoader(document_path, extract_images=False)
        self.pages = loader.load_and_split()
        return self.pages
    
    def setup_retrievers(self):
        if not self.pages:
            self.load_documents()
            
        # Configurar text splitters
        parent_splitter = RecursiveCharacterTextSplitter(
            chunk_size=6000,
            chunk_overlap=300,
            length_function=len,
            add_start_index=True
        )
        
        child_splitter = RecursiveCharacterTextSplitter(chunk_size=400)
        
        # Configurar storage
        in_memory_store = InMemoryStore()
        vector_db_store = Chroma(
            embedding_function=self.embeddings, 
            persist_directory='childVectorDB'
        )
        
        # Configurar Parent Document Retriever
        self.parent_chain_retrival = ParentDocumentRetriever(
            vectorstore=vector_db_store,
            docstore=in_memory_store,
            child_splitter=child_splitter,
            parent_splitter=parent_splitter,
        )
        
        # Adicionar documentos ao retriever
        self.parent_chain_retrival.add_documents(self.pages, ids=None)
        return self.parent_chain_retrival