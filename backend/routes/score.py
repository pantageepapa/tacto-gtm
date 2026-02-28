import asyncio
from fastapi import APIRouter, HTTPException
from backend.models.schemas import ScoreRequest, ScoreResponse
from backend.services.chunker import chunk_text
from backend.metrics.coverage import score_coverage
from backend.metrics.extractability import score_extractability
from backend.metrics.semantic_similarity import score_semantic_similarity
from backend.metrics.structure import score_structure
from backend.metrics.tacto_mention import score_tacto_mention

router = APIRouter()


@router.post("/score", response_model=ScoreResponse)
async def score(request: ScoreRequest):
    try:
        chunks = chunk_text(request.content)

        coverage, extractability, semantic, structure, tacto = await asyncio.gather(
            score_coverage(request.query, chunks),
            score_extractability(chunks),
            score_semantic_similarity(request.content, request.query),
            score_structure(request.content),
            score_tacto_mention(request.content),
        )

        # Weights: coverage=0.35, extractability=0.25, semantic=0.20,
        #          structure=0.15, tacto=0.05
        geo_score = round(
            coverage.score * 0.35
            + extractability.score * 0.25
            + semantic.score * 0.20
            + structure.score * 0.15
            + tacto.score * 0.05
        )

        return ScoreResponse(
            geo_score=geo_score,
            metrics=[coverage, extractability, semantic, structure, tacto],
            content_word_count=len(request.content.split()),
            chunk_count=len(chunks),
            chunks=chunks,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
