from pydantic import BaseModel
from typing import Optional


class CodeHistoryItem(BaseModel):
    id: int
    prompt: str
    generated_code: str
    explanation: Optional[str]
    created_at: str

    class Config:
        orm_mode = True


class QuizHistoryItem(BaseModel):
    id: int
    language: str
    difficulty: str
    questions: str
    answers: Optional[str]
    score: Optional[int]
    created_at: str

    class Config:
        orm_mode = True
