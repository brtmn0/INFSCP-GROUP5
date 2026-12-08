from pydantic import BaseModel, Field


class ItemGroupRequest(BaseModel):
    name: str = Field(description="Item group name", min_length=1, examples=["Vers"])
    description: str = Field(description="Item group description", min_length=1, examples=["Temperature/handling regime: Vers"])
