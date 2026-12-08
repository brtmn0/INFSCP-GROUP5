from pydantic import BaseModel, Field


class ItemTypeResponse(BaseModel):
    id: int = Field(description="Item type id", examples=[1])
    name: str = Field(description="Item type name", examples=["Multipack"])
    description: str = Field(description="Item type description", examples=["Packaging tier: Multipack"])
