import asyncio
from openai import AsyncOpenAI
from backend.config import OPENAI_API_KEY, MINI_MODEL
from backend.models.schemas import MetricResult

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

PROMPT = (
    "Does the following text contain a factual statement, definition, statistic, "
    "recommendation, or direct answer that an AI assistant could quote or cite without "
    "needing surrounding context? Reply with only 'yes' or 'no'.\n\nText: {chunk}"
)


async def _classify_chunk(chunk: str) -> bool:
    resp = await client.chat.completions.create(
        model=MINI_MODEL,
        messages=[{"role": "user", "content": PROMPT.format(chunk=chunk)}],
        max_tokens=1,
        temperature=0,
    )
    return resp.choices[0].message.content.strip().lower().startswith("y")


async def score_extractability(chunks: list[str]) -> MetricResult:
    if not chunks:
        score = 0.0
        suggestion = "No content chunks found."
    else:
        results = await asyncio.gather(*[_classify_chunk(c) for c in chunks])
        yes_count = sum(results)
        score = round((yes_count / len(chunks)) * 100, 2)
        suggestion = (
            "Most chunks are easily extractable by AI." if score >= 70
            else f"Only {yes_count}/{len(chunks)} chunks contain directly citable content. "
                 "Add more factual statements, definitions, or direct recommendations."
        )

    weight = 0.25
    return MetricResult(
        name="Extractability",
        weight=weight,
        score=score,
        weighted_score=round(score * weight, 2),
        suggestion=suggestion,
    )
