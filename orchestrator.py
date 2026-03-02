import asyncio
import numpy as np
import json

from openrouter_client import stream_openrouter

# ==============================
# Thompson Sampling Selection
# ==============================

def select_agent_thompson(agents):

    sampled_scores = []

    for agent in agents:

        if agent.total_queries == 0:
            variance = 1.0
        else:
            variance = 1 / agent.total_queries

        sampled_score = np.random.normal(
            loc=agent.dynamic_score,
            scale=variance
        )

        sampled_scores.append(sampled_score)

    best_index = np.argmax(sampled_scores)

    return agents[best_index]


# ==============================
# Parallel Ensemble Invocation
# ==============================

async def invoke_parallel(agents, query):

    tasks = [
        call_openrouter(agent.model_name, query, agent.description)
        for agent in agents
    ]

    results = await asyncio.gather(*tasks)

    return results


# ==============================
# Streaming Single Agent
# ==============================

async def stream_agent_response(agent, query):

    async for chunk in stream_openrouter(agent.model_name, query):

        try:
            data = json.loads(chunk)

            delta = data["choices"][0]["delta"]

            if "content" in delta:
                yield delta["content"]

        except Exception:
            continue


# ==============================
# Reinforcement Update
# ==============================

def update_agent_metrics(db, agent, latency, cost, confidence):

    agent.total_queries += 1

    # Update latency average
    agent.avg_latency = (
        (agent.avg_latency * (agent.total_queries - 1)) + latency
    ) / agent.total_queries

    # Update cost average
    agent.avg_cost = (
        (agent.avg_cost * (agent.total_queries - 1)) + cost
    ) / agent.total_queries

    # Reward function
    reward = confidence - (0.1 * cost) - (0.1 * latency)

    # Update dynamic score
    agent.dynamic_score = (
        (agent.dynamic_score * (agent.total_queries - 1)) + reward
    ) / agent.total_queries

    db.commit()

    from models import AgentHistory

    history = AgentHistory(
        agent_name=agent.name,
        dynamic_score=agent.dynamic_score,
        avg_latency=agent.avg_latency,
        avg_cost=agent.avg_cost,
        total_queries=agent.total_queries
    )

    db.add(history)
    db.commit()