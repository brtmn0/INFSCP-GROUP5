from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from entity.base import Base


class Item(Base):
    __tablename__ = "item"

    code: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(String(255))

    barcode: Mapped[str] = mapped_column(String(30))
    model_number: Mapped[str] = mapped_column(String(30))
    commodity_code: Mapped[int]
    unit_weight: Mapped[float]

    item_line_id: Mapped[int] = mapped_column(ForeignKey("item_line.id"))
    item_group_id: Mapped[int] = mapped_column(ForeignKey("item_group.id"))
    item_type_id: Mapped[int] = mapped_column(ForeignKey("item_type.id"))

    min_purchase_qty: Mapped[int]
    case_size: Mapped[int]
    packaging_type: Mapped[str] = mapped_column(String(30))
    order_multiple: Mapped[int]

    # supplier_id: Mapped[int] = mapped_column(ForeignKey("supplier.id"))
    supplier_sku: Mapped[str] = mapped_column(String(30))
