import streamlit as st
import sys
import os
import time

# Adicionar o diretório do projeto ao path para importar os módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from chat.chat import ChatBot

# Configuração da página
st.title("Virtual Assistent 🤖")
st.set_page_config(
    page_title="Virtual Assistent",
    page_icon="🤖",
    layout="centered"
)

st.caption("🤖 Conectado ao nosso sistema de IA especializado em empreededorismo")

# Inicializar o chatbot
if "chatbot" not in st.session_state:
    try:
        st.session_state.chatbot = ChatBot()
        st.session_state.chatbot_ready = True
    except Exception as e:
        st.session_state.chatbot_ready = False
        st.session_state.error_message = str(e)

# Verificar se o chatbot foi inicializado corretamente
if not st.session_state.get("chatbot_ready", False):
    st.error(f"❌ Erro ao inicializar o chatbot: {st.session_state.get('error_message', 'Erro desconhecido')}")
    st.stop()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Olá! Sou seu assistente especializado em empreendendorismo. Como posso ajudá-lo hoje? 🚀"}]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Faça uma pergunta sobre empreendendorismo, negócios ou finanças..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            # Obter resposta do nosso chatbot
            assistant_response = st.session_state.chatbot.ask(prompt)
        except Exception as e:
            assistant_response = f"❌ Desculpe, ocorreu um erro: {str(e)}"
        
        # Simulate stream of response with milliseconds delay
        for chunk in assistant_response.split():
            full_response += chunk + " "
            time.sleep(0.02)
            # Add a blinking cursor to simulate typing
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
