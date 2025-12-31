from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

# Load .env (make sure it has OPENROUTER_API_KEY & OPENROUTER_API_BASE)
load_dotenv()

# Setup OpenRouter LLM (OpenAI-compatible)
llm = ChatOpenAI(
    model="mistralai/mistral-7b-instruct:free",   # pick any :free model here
    temperature=0.5,
    max_tokens=200,
    openai_api_base=os.getenv("OPENROUTER_API_BASE", "https://openrouter.ai/api/v1"),
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Prompt
prompt = PromptTemplate(
    template="Write a summary for the following poem:\n\n{poem}",
    input_variables=["poem"]
)

parser = StrOutputParser()

# Load text file
loader = TextLoader("cricket.txt", encoding="utf-8")
docs = loader.load()

print(type(docs))
print(len(docs))
print(docs[0].page_content[:200])  # preview only first 200 chars
print(docs[0].metadata)

# Create chain
chain = prompt | llm | parser

# Run
print(chain.invoke({"poem": docs[0].page_content}))
