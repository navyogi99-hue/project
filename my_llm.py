from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import BaseMessage
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
project=os.getenv('GOOGLE_CLOUD_PROJECT')

def get_llm(model:str)->BaseChatModel:
     return(ChatGoogleGenerativeAI(
     model="gemini-2.5-flash-lite",
     vertexai=True,
     project=project
    )
)