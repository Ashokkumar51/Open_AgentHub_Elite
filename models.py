from sqlalchemy import Column, DateTime, Integer, String, Float
from database import Base

class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True)
    model_name = Column(String(200))
    description = Column(String(255))

    base_accuracy = Column(Float)

    avg_latency = Column(Float, default=0.0)
    avg_cost = Column(Float, default=0.0)
    dynamic_score = Column(Float, default=0.0)

    total_queries = Column(Integer, default=0)


from sqlalchemy import Float, DateTime
from datetime import datetime

class AgentHistory(Base):
    __tablename__ = "agent_history"

    id = Column(Integer, primary_key=True, index=True)
    agent_name = Column(String(255))
    dynamic_score = Column(Float)
    avg_latency = Column(Float)
    avg_cost = Column(Float)
    total_queries = Column(Integer)
    timestamp = Column(DateTime, default=datetime.utcnow)