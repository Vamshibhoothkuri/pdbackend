from pydantic import BaseModel
from typing import List


class DesignModel(BaseModel):
    title: str
    slug: str
    category: str
    section: str
    type: str
    description: str
    images: List[str]
    videos: List[str]
    thumbnail: str