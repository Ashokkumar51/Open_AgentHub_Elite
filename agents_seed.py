from database import SessionLocal
from models import Agent

db = SessionLocal()

agents = [

    Agent(name="ReasoningAgent", model_name="openai/gpt-3.5-turbo",
          description="Answer step-by-step logically",
          base_accuracy=0.93),

    Agent(name="ConciseAgent", model_name="openai/gpt-3.5-turbo",
          description="Give short direct answers",
          base_accuracy=0.85),

    Agent(name="DetailedAgent", model_name="openai/gpt-3.5-turbo",
          description="Provide detailed explanation",
          base_accuracy=0.91),

    Agent(name="CodeAgent", model_name="openai/gpt-3.5-turbo",
          description="Focus on programming answers",
          base_accuracy=0.92),

    Agent(name="AnalyticalAgent", model_name="openai/gpt-3.5-turbo",
          description="Structured analytical responses",
          base_accuracy=0.90),

    Agent(name="CreativeAgent", model_name="openai/gpt-3.5-turbo",
          description="Creative storytelling tone",
          base_accuracy=0.82),

    Agent(name="AcademicAgent", model_name="openai/gpt-3.5-turbo",
          description="Academic research style",
          base_accuracy=0.94),

    Agent(name="BeginnerAgent", model_name="openai/gpt-3.5-turbo",
          description="Explain like beginner",
          base_accuracy=0.87),

    Agent(name="TechnicalAgent", model_name="openai/gpt-3.5-turbo",
          description="Deep technical explanation",
          base_accuracy=0.93),

    Agent(name="DebateAgent", model_name="openai/gpt-3.5-turbo",
          description="Critically debate topic",
          base_accuracy=0.89),
]

for agent in agents:
    db.add(agent)

db.commit()
db.close()