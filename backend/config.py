import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is not set in environment variables")

EMBEDDING_MODEL = "text-embedding-3-small"
MINI_MODEL = "gpt-4o-mini"
SERPAPI_KEY = os.getenv("SERPAPI_KEY")
