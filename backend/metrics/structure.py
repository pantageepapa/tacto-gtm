import json
from openai import AsyncOpenAI
from backend.config import OPENAI_API_KEY, MINI_MODEL
from backend.models.schemas import MetricResult

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

PROMPT = """\
You are evaluating a blog post for GEO (Generative Engine Optimization) structural quality.

Assess the following 5 criteria and return a JSON object only — no explanation, no markdown.

Criteria:
1. "headers" — Does the post use clear section headers or titled sections to organize the content? \
(Counts regardless of format: Markdown ##, ALL CAPS, bold titles, numbered sections, etc.)
2. "faq" — Does the post include a FAQ section, Q&A format, or a set of common questions answered?
3. "short_paragraphs" — Are most paragraphs concise (generally under 100 words)? \
Single long walls of text should fail.
4. "lists" — Does the post use bullet points, numbered lists, or similar enumerated formatting?
5. "clear_intro" — Does the post open with a clear introductory paragraph of at least 2 sentences \
that sets context (not just a title)?

Return exactly: {{"headers": bool, "faq": bool, "short_paragraphs": bool, "lists": bool, "clear_intro": bool}}

Blog post:
{content}"""

LABELS = {
    "headers": "Add section headers to organize the content",
    "faq": "Add a FAQ section to improve AI extractability",
    "short_paragraphs": "Break up long paragraphs; aim for under 100 words each",
    "lists": "Add bullet points or numbered lists for scannability",
    "clear_intro": "Open with a clear intro paragraph of at least 2 sentences",
}


async def score_structure(content: str) -> MetricResult:
    resp = await client.chat.completions.create(
        model=MINI_MODEL,
        messages=[{"role": "user", "content": PROMPT.format(content=content[:6000])}],
        max_tokens=80,
        temperature=0,
    )
    raw = resp.choices[0].message.content.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    try:
        result = json.loads(raw)
        if not isinstance(result, dict):
            raise ValueError
    except (json.JSONDecodeError, ValueError):
        result = {}

    checks = {k: bool(result.get(k, False)) for k in LABELS}
    passing = sum(checks.values())
    failing_labels = [LABELS[k] for k, passed in checks.items() if not passed]
    score = round((passing / 5) * 100, 2)

    suggestion = (
        "All structural checks pass."
        if not failing_labels
        else "; ".join(failing_labels)
    )

    weight = 0.15
    return MetricResult(
        name="Structure",
        weight=weight,
        score=score,
        weighted_score=round(score * weight, 2),
        suggestion=suggestion,
    )
