from pydantic import BaseModel


class SearchRequest(BaseModel):
    category: str
    latitude: float
    longitude: float
    radius: int