from pydantic import BaseModel, Field


class TransferRequest(BaseModel):
    from_location_id: int = Field(description="Id of the source location", ge=1, examples=[369])
    to_location_id: int = Field(description="Id of the destination location", ge=1, examples=[320])
