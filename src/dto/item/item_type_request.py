from pydantic import BaseModel, Field


class ItemTypeRequest(BaseModel):
    name: str = Field(description="Item type name", min_length=1, examples=["Multipack"])
    description: str = Field(description="Item type description", min_length=1, examples=["Packaging tier: Multipack"])

