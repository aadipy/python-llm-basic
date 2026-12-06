from pydantic import BaseModel

class InterviewResponse(BaseModel):
    question: str
    answer: str
    difficulty: str
    example: str
    key_points: list[str]
    follow_up_questions: list[str]