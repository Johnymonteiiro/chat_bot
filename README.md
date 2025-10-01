# SEO Q&A Chatbot

Um chatbot especializado em empreendedorismo, LangChain e OpenAI, que utiliza um sistema de RAG (Retrieval-Augmented Generation) para fornecer respostas precisas sobre empreendedorismo.

## 📋 Pré-requisitos

### Requisitos do Sistema
- **Python**: 3.8 ou superior
- **Sistema Operacional**: Windows, macOS ou Linux

### Dependências Principais
- Streamlit
- LangChain
- OpenAI
- Chroma (Vector Database)
- PyPDF2 (para processamento de PDFs)

## 🚀 Instalação e Configuração

### 1. Clone ou Baixe o Projeto
```bash
# Se usando Git
git clone <url-do-repositorio>
cd chat_bot

# Ou extraia o arquivo ZIP para uma pasta
```

### 2. Configuração do Ambiente Python

#### Opção A: Usando Pipenv (Recomendado)
```bash
# Instalar pipenv se não tiver
pip install pipenv

# Instalar dependências
pipenv install

# Ativar ambiente virtual
pipenv shell
```

#### Opção B: Usando pip e venv
```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Instalar dependências
pip install streamlit langchain openai chromadb pypdf2 python-dotenv
```

### 3. Configuração da API OpenAI

1. **Obter Chave da API**:
   - Acesse [OpenAI Platform](https://platform.openai.com/)
   - Crie uma conta ou faça login
   - Vá para "API Keys" e gere uma nova chave

2. **Configurar Variável de Ambiente**:
   
   **Windows (PowerShell):**
   ```powershell
   $env:OPENAI_API_KEY="sua-chave-api-aqui"
   ```
   
   **Windows (CMD):**
   ```cmd
   set OPENAI_API_KEY=sua-chave-api-aqui
   ```
   
   **macOS/Linux:**
   ```bash
   export OPENAI_API_KEY="sua-chave-api-aqui"
   ```

3. **Ou criar arquivo .env** (opcional):
   ```bash
   # Criar arquivo .env na raiz do projeto
   echo "OPENAI_API_KEY=sua-chave-api-aqui" > .env
   ```

### 4. Preparação dos Documentos

1. **Adicionar Documentos PDF**:
   - Coloque seus arquivos PDF na pasta `doc/`
   - O sistema já inclui um `manual.pdf` como exemplo
   - Formatos suportados: PDF

2. **Verificar Estrutura de Pastas**:
   ```
   chat_bot/
   ├── app.py
   ├── chat/
   │   ├── chat.py
   │   ├── setup.py
   │   └── template.py
   ├── doc/
   │   └── manual.pdf
   ├── childVectorDB/
   └── README.md
   ```

## 🏃‍♂️ Como Executar

### 1. Ativar Ambiente Virtual
```bash
# Se usando pipenv
pipenv shell

# Se usando venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 2. Executar a Aplicação
```bash
streamlit run app.py
```

### 3. Acessar a Interface
- A aplicação abrirá automaticamente no navegador
- URL padrão: `http://localhost:8501`
- Se não abrir automaticamente, acesse o link manualmente

## 🔧 Configurações Avançadas

### Personalizar Template de Resposta
Edite o arquivo `chat/template.py` para modificar:
- Estilo das respostas
- Idioma padrão
- Instruções específicas para o chatbot

### Adicionar Novos Documentos
1. Coloque novos PDFs na pasta `doc/`
2. Delete a pasta `childVectorDB/` (será recriada automaticamente)
3. Reinicie a aplicação

### Configurar Modelo OpenAI
No arquivo `chat/setup.py`, você pode alterar:
- Modelo utilizado (padrão: gpt-3.5-turbo)
- Temperatura das respostas
- Parâmetros de busca no vector database

## 🐛 Solução de Problemas

### Erro: "OpenAI API key not found"
- Verifique se a variável de ambiente `OPENAI_API_KEY` está configurada
- Confirme se a chave da API está correta e ativa

### Erro: "No module named 'chat'"
- Verifique se está executando o comando na pasta raiz do projeto
- Confirme se a estrutura de pastas está correta

### Erro: "Failed to load vector database"
- Delete a pasta `childVectorDB/` e reinicie a aplicação
- Verifique se há arquivos PDF na pasta `doc/`

### Aplicação não carrega
- Verifique se todas as dependências estão instaladas
- Confirme se o Python 3.8+ está sendo usado
- Tente executar: `pip install --upgrade streamlit`

### Respostas lentas ou timeout
- Verifique sua conexão com a internet
- Considere usar um modelo mais rápido (gpt-3.5-turbo)
- Verifique se há créditos suficientes na conta OpenAI

## 📁 Estrutura do Projeto

```
chat_bot/
├── app.py                 # Interface Streamlit principal
├── chat/
│   ├── chat.py           # Classe principal do chatbot
│   ├── setup.py          # Configuração do sistema RAG
│   └── template.py       # Templates de resposta
├── doc/
│   └── manual.pdf        # Documentos para treinamento
├── childVectorDB/        # Base de dados vetorial (auto-gerada)
├── Pipfile              # Dependências (pipenv)
├── Pipfile.lock         # Lock das dependências
└── README.md            # Este arquivo
```

## 🔄 Atualizações e Manutenção

### Atualizar Dependências
```bash
# Com pipenv
pipenv update

# Com pip
pip install --upgrade streamlit langchain openai chromadb
```

### Limpar Cache
```bash
# Limpar cache do Streamlit
streamlit cache clear

# Recriar base de dados vetorial
# Delete a pasta childVectorDB/ e reinicie
```

## 📞 Suporte

Para problemas ou dúvidas:
1. Verifique a seção "Solução de Problemas" acima
2. Confirme se seguiu todos os passos de instalação
3. Verifique os logs no terminal para mensagens de erro específicas

## 📝 Notas Importantes

- **Custos**: O uso da API OpenAI gera custos. Monitore seu uso na plataforma OpenAI
- **Segurança**: Nunca compartilhe sua chave da API OpenAI
- **Performance**: A primeira execução pode ser mais lenta devido à criação da base vetorial
- **Documentos**: Quanto mais documentos relevantes, melhores serão as respostas

---

**Versão**: 1.0  
**Última Atualização**: Janeiro 2025