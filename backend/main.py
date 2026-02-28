from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.score import router as score_router

app = FastAPI(title="GEO Blog Post Scorer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(score_router)


@app.get("/health")
async def health():
    return {"status": "ok"}
