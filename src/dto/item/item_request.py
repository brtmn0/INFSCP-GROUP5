from pydantic import BaseModel, Field


class ItemRequest(BaseModel):
    code: str = Field(description="Unique item code", min_length=1, examples=["ITM-000001"])
    description: str = Field(description="Item description", min_length=1, examples=["Jumbo Summer Sprinkles IJsjes 6 Stuks"])

    barcode: str = Field(description="Item barcode", min_length=1, examples=["4313291212776"])
    model_number: str = Field(description="Item model number", min_length=1, examples=["VS-10414"])
    commodity_code: int = Field(description="Item commodity code", ge=1, examples=[6268604])
    unit_weight: float = Field(description="Weight of one unit", gt=0, examples=[0.336])

    item_line_id: int = Field(description="Id of the item line", ge=1, examples=[5])
    item_group_id: int = Field(description="Id of the item group", ge=1, examples=[3])
    item_type_id: int = Field(description="Id of the item type", ge=1, examples=[2])

    min_purchase_qty: int = Field(description="Minimum quantity to purchase", ge=1, examples=[24])
    case_size: int = Field(description="Number of units in a case", ge=1, examples=[6])
    packaging_type: str = Field(description="Item packaging type", min_length=1, examples=["Case"])
    order_multiple: int = Field(description="Orders must be a multiple of this quantity", ge=1, examples=[1])

    # supplier_id: int = Field(description="Id of the supplier", ge=1, examples=[17])
    supplier_sku: str = Field(description="Item code used by the supplier", min_length=1, examples=["SKU-9642297"])
