import asyncio
from backend.config import SERPAPI_KEY
from backend.models.schemas import MetricResult
from backend.services.serp import get_serp_results
from backend.services.embeddings import get_embedding
from backend.services.similarity import cosine_similarity


async def score_semantic_similarity(content: str, query: str) -> MetricResult:
    weight = 0.20

    if not SERPAPI_KEY:
        return MetricResult(
            name="Semantic Similarity",
            weight=weight,
            score=0.0,
            weighted_score=0.0,
            suggestion="SERPAPI_KEY not configured. This metric requires a SerpAPI key.",
        )

    serp_results = await get_serp_results(query)
    if not serp_results:
        return MetricResult(
            name="Semantic Similarity",
            weight=weight,
            score=0.0,
            weighted_score=0.0,
            suggestion="No competitor pages found for comparison.",
        )

    snippets = [r["snippet"] for r in serp_results if r["snippet"]]
    urls = [r["url"] for r in serp_results]

    if not snippets:
        return MetricResult(
            name="Semantic Similarity",
            weight=weight,
            score=0.0,
            weighted_score=0.0,
            suggestion="No snippet text available from search results.",
            debug_items=urls,
        )

    embeddings = await asyncio.gather(
        get_embedding(content),
        *[get_embedding(s) for s in snippets],
    )
    content_emb = embeddings[0]
    snippet_embs = embeddings[1:]

    avg_sim = sum(cosine_similarity(content_emb, se) for se in snippet_embs) / len(snippet_embs)

    # Normalize to the practical range of text-embedding-3-small cosine similarities.
    # ~0.20 = unrelated content, ~0.85 = near-identical content.
    # This spreads scores across 0–100 rather than compressing everything into 50–75.
    MIN_SIM, MAX_SIM = 0.20, 0.85
    score = round(max(0.0, min(1.0, (avg_sim - MIN_SIM) / (MAX_SIM - MIN_SIM))) * 100, 2)

    suggestion = (
        "Your content is semantically aligned with top-ranking pages." if score >= 70
        else "Your content diverges semantically from top-ranking pages. Review competitor content."
    )

    return MetricResult(
        name="Semantic Similarity",
        weight=weight,
        score=score,
        weighted_score=round(score * weight, 2),
        suggestion=suggestion,
        debug_items=urls,
    )
