from abc import ABC, abstractmethod

from entity.inventory import Inventory
from repository.interface.base_repository_interface import BaseRepositoryInterface


class InventoryRepositoryInterface(BaseRepositoryInterface[Inventory], ABC):
    @abstractmethod
    def get_all_by_item(self, item_id: int) -> list[Inventory]:
        pass

    @abstractmethod
    def get_by_item_and_location(self, item_id: int, location_id: int) -> Inventory | None:
        pass
