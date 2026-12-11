from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from entity.base import Base


class Transfer(Base):
    __tablename__ = "transfer"

    from_location_id: Mapped[int] = mapped_column(ForeignKey("location.id"))
    to_location_id: Mapped[int] = mapped_column(ForeignKey("location.id"))
    transfer_status: Mapped[str] = mapped_column(String(30))
