# Scene model
from pydantic import BaseModel

class Scene(BaseModel):
    text: str
    chapter: int
    story_time: str
