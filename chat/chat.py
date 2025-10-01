from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from .template import CHAT_TEMPLATE
from .setup import ChatSetup, LoadDocuments


class ChatBot:
    def __init__(self):
        self.setup = ChatSetup()
        self.embeddings, self.llm_model = self.setup.setup_models() # Inicializando os modelos
        self.load_documents = LoadDocuments(self.embeddings) # Carregando os documentos
        self.parent_chain_retrival = self.load_documents.setup_retrievers() # Configurando os retrievers
        self.chain = None
        self.setup_chain()  # Chamando setup_chain() para configurar a chain
    
    def setup_chain(self):
        rag_prompt = PromptTemplate.from_template(CHAT_TEMPLATE)
        # Setup da chain
        setup_retriever = RunnableParallel({
            "context": self.parent_chain_retrival, 
            "question": RunnablePassthrough()
        })
        output_parser = StrOutputParser()
        
        # Criar a chain completa
        self.chain = setup_retriever | rag_prompt | self.llm_model | output_parser
    
    
    #   Método para fazer perguntas ao chatbot
    def ask(self, question: str) -> str:
        try:
            if self.chain is None:
                return "Erro: Chain não foi configurada corretamente."
            response = self.chain.invoke(question)
            return response
        except Exception as e:
            return f"Erro: {str(e)}"