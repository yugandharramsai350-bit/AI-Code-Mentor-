from pydantic import BaseModel


class ExplainCodeRequest(BaseModel):
    language: str
    code: str


class FindBugsRequest(BaseModel):
    language: str
    code: str


class GenerateCodeRequest(BaseModel):
    prompt: str


class GenerateQuizRequest(BaseModel):
    language: str
    difficulty: str
    num_questions: int
