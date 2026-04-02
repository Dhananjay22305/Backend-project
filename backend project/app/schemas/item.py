from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# Base properties shared across Create and Response
class ItemBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=500)

# This is the one the error is complaining about!
class ItemCreate(ItemBase):
    pass

# This is the second one the error is complaining about!
class ItemUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3)
    description: Optional[str] = None
    is_active: Optional[bool] = None

class ItemResponse(ItemBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True