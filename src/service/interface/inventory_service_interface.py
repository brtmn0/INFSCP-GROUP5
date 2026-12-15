from abc import ABC, abstractmethod

from dto.inventory.inventory_request import InventoryRequest
from entity.inventory import Inventory


class InventoryServiceInterface(ABC):
    @abstractmethod
    def get_all_inventories(self, page: int) -> list[Inventory]:
        pass

    @abstractmethod
    def get_inventory_by_id(self, inventory_id: int) -> Inventory:
        pass

    @abstractmethod
    def get_inventories_for_item(self, item_id: int) -> list[Inventory]:
        pass

    @abstractmethod
    def create_inventory(self, request: InventoryRequest) -> tuple[Inventory, bool]:
        """Return the saved row and whether it was newly created."""
        pass

    @abstractmethod
    def update_inventory(self, inventory_id: int, request: InventoryRequest) -> Inventory:
        pass

    @abstractmethod
    def delete_inventory(self, inventory_id: int) -> None:
        pass
