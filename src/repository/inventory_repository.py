from sqlalchemy import select
from sqlalchemy.orm import Session

from entity.inventory import Inventory
from repository.base_repository import BaseRepository
from repository.interface.inventory_repository_interface import InventoryRepositoryInterface


class InventoryRepository(BaseRepository[Inventory], InventoryRepositoryInterface):
    def get_all(self, offset: int = 0, limit: int = 20) -> list[Inventory]:
        # A stable order keeps page boundaries predictable after updates.
        statement = select(Inventory).order_by(Inventory.id).offset(offset).limit(limit)
        with Session(self.engine) as session:
            return list(session.scalars(statement))

    def get_all_by_item(self, item_id: int) -> list[Inventory]:
        statement = select(Inventory).where(Inventory.item_id == item_id).order_by(Inventory.id)
        with Session(self.engine) as session:
            return list(session.scalars(statement))

    def get_by_item_and_location(self, item_id: int, location_id: int) -> Inventory | None:
        statement = select(Inventory).where(
            Inventory.item_id == item_id,
            Inventory.location_id == location_id,
        )
        with Session(self.engine) as session:
            return session.scalars(statement).one_or_none()
