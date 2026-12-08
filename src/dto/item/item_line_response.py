from pydantic import BaseModel, Field


class ItemLineResponse(BaseModel):
    id: int = Field(description="Item line id", examples=[1])
    name: str = Field(description="Item line name", examples=["Aardappelen, groente en fruit"])
    description: str = Field(description="Item line description", examples=["Jumbo assortment line: Aardappelen, groente en fruit"])
