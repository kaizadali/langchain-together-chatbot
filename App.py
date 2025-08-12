from langchain_perplexity import ChatPerplexity
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_together import ChatTogether
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st
import os
from dotenv import load_dotenv

os.environ["TOGETHER_API_KEY"] = "6f8984b38c69b50bc30f95ae4dc0dc0f125e34671cc3bfc23aa1719da6352f59"


### Prompt template

prompt=ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the user queries."),
("human", "Question: {question}")

    ]
)

## Streamlit framework
st.title('Langchain demo with Toghether ai')
input_text=st.text_input("Search the topic you want")

# Initialize the Together LLM
llm = ChatTogether(model="meta-llama/Llama-3-70b-chat-hf")
output_parser=StrOutputParser()

chain=prompt|llm|output_parser


if input_text:
    st.write(chain.invoke({'question':input_text}))
