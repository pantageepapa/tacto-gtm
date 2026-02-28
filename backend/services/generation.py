from openai import AsyncOpenAI
from backend.config import OPENAI_API_KEY, GENERATION_MODEL

client = AsyncOpenAI(api_key=OPENAI_API_KEY)


async def generate_blog_post(prompt: str) -> str:
    response = await client.chat.completions.create(
        model=GENERATION_MODEL,
        messages=[
            {
                "role": "system",
                "content": prompt,
            },
        ],
    )
    return response.choices[0].message.content
