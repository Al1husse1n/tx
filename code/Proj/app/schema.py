from pydantic import BaseModel

class Ad(BaseModel):
    """
    Schema for returning ad information.
    """
    id: int
    name: str
    category: str
    score: int

class User(BaseModel):
    """
    Optional schema for users (not strictly needed in endpoint, but useful for extensions).
    """
    id: int
    name: str