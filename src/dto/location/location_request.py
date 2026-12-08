from pydantic import BaseModel, Field


class LocationRequest(BaseModel):
    warehouse_id: int = Field(description="Id of the warehouse", ge=1, examples=[1])
    code: str = Field(
        description="Unique location code",
        min_length=1,
        max_length=30,
        examples=["VGH-AMB-A01"],
    )
    name: str = Field(
        description="Location name",
        min_length=1,
        max_length=100,
        examples=["Zone A Aisle 1"],
    )
