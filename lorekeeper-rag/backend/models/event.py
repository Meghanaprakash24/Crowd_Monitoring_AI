# Event model
from pydantic import BaseModel
from typing import List, Optional


class Event(BaseModel):
    

    content: str                 # Event description
    chapter: int                 # Story chapter number
    story_time: Optional[str]    # In-world time (e.g., Year 102, Autumn)
    location: Optional[str] = None
    characters: List[str] = []
