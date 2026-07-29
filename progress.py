from pydantic import BaseModel
from typing import Optional


class ProgressResponse(BaseModel):
    quizzes_completed: int
    bugs_fixed: int
    code_explanations: int
    codes_generated: int
    weekly_stats: Optional[str]
    monthly_stats: Optional[str]

    class Config:
        orm_mode = True


class ProgressUpdate(BaseModel):
    quizzes_completed: Optional[int]
    bugs_fixed: Optional[int]
    code_explanations: Optional[int]
    codes_generated: Optional[int]
    weekly_stats: Optional[str]
    monthly_stats: Optional[str]
