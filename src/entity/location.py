from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from entity.base import Base


class Location(Base):
    __tablename__ = "location"

    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouse.id"))
    code: Mapped[str] = mapped_column(String(30))
    name: Mapped[str] = mapped_column(String(100))
