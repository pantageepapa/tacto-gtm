from pydantic import BaseModel


class ScoreRequest(BaseModel):
    content: str
    query: str


class MetricResult(BaseModel):
    name: str
    weight: float
    score: float
    weighted_score: float
    suggestion: str
    debug_items: list[str] = []


class ScoreResponse(BaseModel):
    geo_score: int
    metrics: list[MetricResult]
    content_word_count: int
    chunk_count: int
    chunks: list[str]
