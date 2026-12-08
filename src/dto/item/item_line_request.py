from pydantic import BaseModel, Field


class ItemLineRequest(BaseModel):
    name: str = Field(description="Item line name", min_length=1, examples=["Aardappelen, groente en fruit"])
    description: str = Field(description="Item line description", min_length=1, examples=["Jumbo assortment line: Aardappelen, groente en fruit"])
