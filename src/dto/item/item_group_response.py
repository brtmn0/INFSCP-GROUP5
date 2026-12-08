from pydantic import BaseModel, Field


class ItemGroupResponse(BaseModel):
    id: int = Field(description="Item group id", examples=[1])
    name: str = Field(description="Item group name", examples=["Vers"])
    description: str = Field(description="Item group description", examples=["Temperature/handling regime: Vers"])
