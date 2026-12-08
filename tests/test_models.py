from pydantic import ValidationError
import pytest
from models import InterviewResponse

def test_interview_response_model():
    response = InterviewResponse(
        question="What is API?",
        answer="API allows applications to communicate.",
        difficulty="easy",
        example="REST API",
        key_points=["Communication", "Integration"],
        follow_up_questions=["What is REST?"]
    )

    assert response.question == "What is API?"  
    assert response.answer == "API allows applications to communicate."
    assert response.difficulty == "easy"

def test_invalid_difficulty():
    with pytest.raises(ValidationError):
        InterviewResponse(
            question="What is API?",
            answer="API allows applications to communicate.",
            difficulty="extreme",  # Invalid difficulty
            example="REST API",
            key_points=["Communication", "Integration"],
            follow_up_questions=["What is REST?"]
        )

def test_key_points_must_be_a_list():
    with pytest.raises(ValidationError):
        InterviewResponse(
            question="What is API?",
            answer="API allows applications to communicate.",
            difficulty="easy",
            example="REST API",
            key_points="Communication, Integration",  # Invalid type
            follow_up_questions=["What is REST?"]
        )