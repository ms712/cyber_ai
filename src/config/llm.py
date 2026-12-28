from crewai import LLM
from dotenv import load_dotenv
import os

load_dotenv()

openai_llm = LLM(model=os.getenv("MODEL"),max_completion_tokens=4096,frequency_penalty=0.0,
    presence_penalty=0.0)



