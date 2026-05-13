from dotenv import load_dotenv
import os

load_dotenv()

print(os.getenv("GROQ_API_KEY"))


from langchain_groq import ChatGroq
import os

def load_llm():
    lllm = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama3-8b-8192"
    )

    return lllm