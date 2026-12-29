

from pydantic import BaseModel


class NoteIn(BaseModel):
    title: str
    content: str


class AIAskRequest(BaseModel):
    question: str
