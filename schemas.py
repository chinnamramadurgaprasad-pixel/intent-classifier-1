from pydantic import BaseModel
from typing import List

class ClassificationMetadata(BaseModel):

    domain: str

    intent: List[str]

    jurisdiction: List[str]

    temporal: bool

    complexity: str = ""

    routing_decision: str = ""