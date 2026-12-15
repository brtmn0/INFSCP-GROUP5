from sqlalchemy import ForeignKey, Integer, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from entity.base import Base


class Inventory(Base):
    __tablename__ = "inventory"

    __table_args__ = (UniqueConstraint("item_id", "location_id", name="uq_inventory_item_location"),)

    item_id: Mapped[int] = mapped_column(ForeignKey("item.id"))
    location_id: Mapped[int] = mapped_column(ForeignKey("location.id"))
    quantity_on_hand: Mapped[int] = mapped_column(Integer)
    quantity_expected: Mapped[int] = mapped_column(Integer)
    quantity_ordered: Mapped[int] = mapped_column(Integer)
    quantity_allocated: Mapped[int] = mapped_column(Integer)