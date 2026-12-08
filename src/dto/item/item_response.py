from pydantic import BaseModel, Field


class ItemResponse(BaseModel):
    id: int = Field(description="Item id", examples=[1])
    code: str = Field(description="Unique item code", examples=["ITM-000001"])
    description: str = Field(description="Item description", examples=["Jumbo Summer Sprinkles IJsjes 6 Stuks"])

    barcode: str = Field(description="Item barcode", examples=["4313291212776"])
    model_number: str = Field(description="Item model number", examples=["VS-10414"])
    commodity_code: int = Field(description="Item commodity code", examples=[6268604])
    unit_weight: float = Field(description="Weight of one unit", examples=[0.336])

    item_line_id: int = Field(description="Id of the item line", examples=[5])
    item_group_id: int = Field(description="Id of the item group", examples=[3])
    item_type_id: int = Field(description="Id of the item type", examples=[2])

    min_purchase_qty: int = Field(description="Minimum quantity to purchase", examples=[24])
    case_size: int = Field(description="Number of units in a case", examples=[6])
    packaging_type: str = Field(description="Item packaging type", examples=["Case"])
    order_multiple: int = Field(description="Orders must be a multiple of this quantity", examples=[1])

    # supplier_id: int = Field(description="Id of the supplier", examples=[17])
    supplier_sku: str = Field(description="Item code used by the supplier", examples=["SKU-9642297"])
