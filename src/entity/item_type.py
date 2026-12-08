from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from entity.base import Base


class ItemType(Base):
    __tablename__ = "item_type"

    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(255))
