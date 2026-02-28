from openai import AsyncOpenAI
from backend.config import OPENAI_API_KEY, EMBEDDING_MODEL

client = AsyncOpenAI(api_key=OPENAI_API_KEY)


async def get_embedding(text: str) -> list[float]:
    response = await client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text,
    )
    return response.data[0].embedding
