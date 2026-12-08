from pydantic import BaseModel
from typing import Literal

class InterviewResponse(BaseModel):
    question: str
    answer: str
    difficulty: Literal['easy', 'medium', 'hard']
    example: str
    key_points: list[str]
    follow_up_questions: list[str]