
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st


# Load environment variables from .env file
load_dotenv()

# streamlit page setup configuration

st.set_page_config(
    page_title= "Multi-model-chatbot",
    page_icon="👾",
    layout = "centered"
)

st.title("👾multi-model Generative AI Chatbot")

# side bar for model selection

model_options = ["Groq", "OpenAI", "Ollama", "Google Gemini"]

st.sidebar.title("Model Selection")
st.sidebar.markdown("Select the AI model you want to interact with.")
selected_model = st.sidebar.selectbox("Choose a model:", model_options)

# Initiating the chat history

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# showing chat history

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# initiate llm models

def get_llm_instance(model_name):
    if model_name == "Groq":
        return ChatGroq(model = "llama-3.3-70b-versatile", temperature = 0.2)
    elif model_name == "OpenAI":
        return ChatOpenAI(model = "gpt-3.5-turbo", temperature = 0.2)
    elif model_name == "Ollama":
        return ChatOllama(model = "gemma2:2b", temperature = 0.2)  # local ollama model
    elif model_name == "Google Gemini":
        return ChatGoogleGenerativeAI(model = "gemini-2.5-flash", temperature = 0.2)
    else:
        return ChatGroq(model = "llama-3.3-70b-versatile", temperature = 0.2)
        

# get the llm
llm = get_llm_instance(selected_model)

# user input
user_input = st.chat_input("Ask anything...")

# code to handle user input and genearate response
if user_input:

    # display user message in chat
    st.chat_message("user").markdown(user_input)

    st.session_state.chat_history.append({"role":"user","content":user_input})

    response = llm.invoke(
         input =[{"role":"system","content":"You are a helpful chat assistant.Be concise and accurate."}, *st.session_state.chat_history]
    )
    assistant_output = response.content
    
    st.session_state.chat_history.append({"role":"assistant","content":assistant_output})
    # display assistant message in chat
    with st.chat_message("assistant"):
        st.markdown(assistant_output)
                
    
    
