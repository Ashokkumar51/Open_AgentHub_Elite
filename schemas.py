from pydantic import BaseModel

class AgentCreate(BaseModel):
    name: str
    model_name: str
    description: str
    base_accuracy: float