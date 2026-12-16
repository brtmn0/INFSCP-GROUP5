from typing import Annotated

from pydantic import BaseModel, Field

PositiveId = Annotated[int, Field(ge=1, le=2147483647)]
Quantity = Annotated[int, Field(ge=0, le=2147483647)]


class InventoryRequest(BaseModel):
    item_id: PositiveId
    location_id: PositiveId
    quantity_on_hand: Quantity
    quantity_expected: Quantity
    quantity_ordered: Quantity
    quantity_allocated: Quantity
