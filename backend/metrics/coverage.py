import asyncio
from openai import AsyncOpenAI
from backend.config import OPENAI_API_KEY, MINI_MODEL
from backend.models.schemas import MetricResult
from backend.services.embeddings import get_embedding
from backend.services.similarity import cosine_similarity

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

PROMPT = """\
You are evaluating how well a blog post covers a target query for GEO (Generative Engine Optimization).

Target query: "{query}"
Coverage score: {score}/100
Most relevant passage found:
\"\"\"{best_chunk}\"\"\"

In 1-2 sentences, give specific and actionable feedback. If the score is low, explain what angle \
or subtopic is missing to better address the query. If the score is high, confirm what the post \
does well. Be direct and concrete — no generic advice."""


async def _get_suggestion(query: str, score: float, best_chunk: str) -> str:
    resp = await client.chat.completions.create(
        model=MINI_MODEL,
        messages=[{"role": "user", "content": PROMPT.format(
            query=query,
            score=round(score),
            best_chunk=best_chunk[:400],
        )}],
        max_tokens=80,
        temperature=0,
    )
    return resp.choices[0].message.content.strip()


async def score_coverage(query: str, chunks: list[str]) -> MetricResult:
    if not chunks:
        return MetricResult(
            name="Query Coverage",
            weight=0.35,
            score=0.0,
            weighted_score=0.0,
            suggestion="No content chunks found to evaluate.",
        )

    embeddings = await asyncio.gather(get_embedding(query), *[get_embedding(c) for c in chunks])
    query_emb = embeddings[0]
    chunk_embs = embeddings[1:]

    similarities = [cosine_similarity(query_emb, ce) for ce in chunk_embs]
    max_sim = max(similarities)
    best_chunk = chunks[similarities.index(max_sim)]

    MIN_SIM, MAX_SIM = 0.20, 0.85
    score = round(max(0.0, min(1.0, (max_sim - MIN_SIM) / (MAX_SIM - MIN_SIM))) * 100, 2)

    suggestion = await _get_suggestion(query, score, best_chunk)

    weight = 0.35
    return MetricResult(
        name="Query Coverage",
        weight=weight,
        score=score,
        weighted_score=round(score * weight, 2),
        suggestion=suggestion,
    )
