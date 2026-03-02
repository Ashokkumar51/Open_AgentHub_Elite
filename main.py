from fastapi.responses import StreamingResponse
import time
from models import AgentHistory
from fastapi import FastAPI, Depends
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
from models import Agent
from orchestrator import (
    select_agent_thompson,
    update_agent_metrics
)
from openrouter_client import stream_openrouter

app = FastAPI()

# Create table automatically on startup
Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Advanced Multi-Agent Platform with Thompson Sampling 🚀"}


@app.get("/agents")
def get_agents(db: Session = Depends(get_db)):
    return db.query(Agent).all()


@app.get("/leaderboard")
def leaderboard(db: Session = Depends(get_db)):
    agents = db.query(Agent).all()
    ranked = sorted(agents, key=lambda x: x.dynamic_score, reverse=True)

    return [
        {
            "rank": i + 1,
            "name": agent.name,
            "dynamic_score": agent.dynamic_score,
            "avg_latency": agent.avg_latency,
            "avg_cost": agent.avg_cost,
            "total_queries": agent.total_queries
        }
        for i, agent in enumerate(ranked)
    ]

@app.get("/analytics")
def get_analytics(db: Session = Depends(get_db)):

    history = db.query(AgentHistory).order_by(AgentHistory.timestamp).all()

    return [
        {
            "agent_name": h.agent_name,
            "dynamic_score": h.dynamic_score,
            "avg_latency": h.avg_latency,
            "total_queries": h.total_queries,
            "timestamp": h.timestamp.isoformat()
        }
        for h in history
    ]


@app.post("/query")
async def handle_query(query: str, db: Session = Depends(get_db)):

    agents = db.query(Agent).all()

    # ===== SELECT ONE AGENT USING THOMPSON SAMPLING =====
    selected_agent = select_agent_thompson(agents)

    start_time = time.time()
    full_text = ""

    async def event_generator():
        nonlocal full_text

        # ===== TRUE TOKEN STREAMING FROM OPENROUTER =====
        async for token in stream_openrouter(selected_agent.model_name, query):
            full_text += token
            yield token

        latency = time.time() - start_time
        confidence = 1.0  # Can improve later

        # ===== UPDATE REINFORCEMENT METRICS AFTER STREAM FINISH =====
        update_agent_metrics(
            db,
            selected_agent,
            latency,
            0.0,
            confidence
        )

        # ===== FOOTER =====
        footer = f"\n\n— {selected_agent.name} | Latency: {latency:.2f}s | Confidence: {confidence:.2f}"
        yield footer

    return StreamingResponse(event_generator(), media_type="text/plain")