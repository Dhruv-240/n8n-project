
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

@app.post("/your-endpoint")
async def summarize(request: Request):
    body = await request.json()
    topic = body.get("topic", "")

    return JSONResponse({
        "topic": topic,
        "results": [
            {
                "title": "Fake Paper on Transformers",
                "link": "https://arxiv.org/abs/fake1234",
                "authors": ["Doe", "Smith"],
                "summary": [
                    "Discusses fake transformer models.",
                    "Claims impressive fake results.",
                    "Built using imaginary data."
                ],
                "tldr": "Transformers are cool, even when fake.",
                "gaps": "Doesn't exist in reality.",
                "published_date": "2025-01-01",
                "category": "cs.CL"
            }
        ]
    })
