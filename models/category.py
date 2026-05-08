from pydantic import BaseModel
from typing import List


class CategoryModel(BaseModel):
    name: str
    slug: str
    sections: List[str]