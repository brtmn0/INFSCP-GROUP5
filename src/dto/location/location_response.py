from pydantic import BaseModel, Field


class LocationResponse(BaseModel):
    id: int = Field(description="Location id", examples=[1])
    warehouse_id: int = Field(description="Warehouse id", examples=[1])
    code: str = Field(description="Unique location code", examples=["VGH-AMB-A01"])
    name: str = Field(description="Location name", examples=["Zone A Aisle 1"])
