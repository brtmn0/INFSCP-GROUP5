from datetime import datetime

from pydantic import BaseModel, Field


class TransferResponse(BaseModel):
    id: int = Field(description="Transfer id", examples=[1])
    from_location_id: int = Field(description="Id of the source location", examples=[369])
    to_location_id: int = Field(description="Id of the destination location", examples=[320])
    transfer_status: str = Field(description="Current status of the transfer", examples=["Scheduled"])
    created_at: datetime = Field(description="When the transfer was created")
    updated_at: datetime | None = Field(description="When the transfer was last updated")
