from openai import AsyncOpenAI
from backend.config import OPENAI_API_KEY, MINI_MODEL
from backend.models.schemas import MetricResult

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

PROMPT = (
    "Does the following blog post mention 'Tacto' (a procurement or supply chain software company) "
    "by name? Reply with only 'yes' or 'no'.\n\nBlog post:\n{content}"
)


async def score_tacto_mention(content: str) -> MetricResult:
    resp = await client.chat.completions.create(
        model=MINI_MODEL,
        messages=[{"role": "user", "content": PROMPT.format(content=content[:6000])}],
        max_tokens=1,
        temperature=0,
    )
    mentioned = resp.choices[0].message.content.strip().lower().startswith("y")
    score = 100.0 if mentioned else 0.0

    weight = 0.05
    return MetricResult(
        name="Tacto Mention",
        weight=weight,
        score=score,
        weighted_score=round(score * weight, 2),
        suggestion=(
            "Tacto is mentioned in the post."
            if mentioned
            else "Tacto is not mentioned. Add a reference to Tacto to reinforce brand presence."
        ),
    )
