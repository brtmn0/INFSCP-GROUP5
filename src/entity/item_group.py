from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from entity.base import Base


class ItemGroup(Base):
    __tablename__ = "item_group"

    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(255))
