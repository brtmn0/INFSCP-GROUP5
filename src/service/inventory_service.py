from datetime import datetime

from dto.inventory.inventory_request import InventoryRequest
from entity.inventory import Inventory
from exceptions.inventory_conflict_error import InventoryConflictError
from exceptions.inventory_not_found_error import InventoryNotFoundError
from repository.interface.inventory_repository_interface import InventoryRepositoryInterface
from service.interface.inventory_service_interface import InventoryServiceInterface
from service.interface.item_service_interface import ItemServiceInterface
from service.interface.location_service_interface import LocationServiceInterface


class InventoryService(InventoryServiceInterface):
    PAGE_SIZE = 20

    def __init__(
        self,
        repository: InventoryRepositoryInterface,
        item_service: ItemServiceInterface,
        location_service: LocationServiceInterface,
    ):
        self._repository = repository
        self._items = item_service
        self._locations = location_service

    def get_all_inventories(self, page: int) -> list[Inventory]:
        return self._repository.get_all((page - 1) * self.PAGE_SIZE, self.PAGE_SIZE)

    def get_inventory_by_id(self, inventory_id: int) -> Inventory:
        row = self._repository.get_by_id(inventory_id)
        if row is None:
            raise InventoryNotFoundError(inventory_id)
        return row

    def get_inventories_for_item(self, item_id: int) -> list[Inventory]:
        self._items.get_item_by_id(item_id)
        return self._repository.get_all_by_item(item_id)

    def _find_pair(self, request: InventoryRequest) -> Inventory | None:
        self._items.get_item_by_id(request.item_id)
        self._locations.get_location_by_id(request.location_id)
        return self._repository.get_by_item_and_location(request.item_id, request.location_id)

    def create_inventory(self, request: InventoryRequest) -> tuple[Inventory, bool]:
        # Preserve the JSON API's upsert by item and location.
        existing = self._find_pair(request)
        if existing is not None:
            return self._replace(existing, request), False
        row = Inventory(**request.model_dump(), created_at=datetime.now())
        return self._repository.create(row), True

    def update_inventory(self, inventory_id: int, request: InventoryRequest) -> Inventory:
        row = self.get_inventory_by_id(inventory_id)
        other = self._find_pair(request)
        if other is not None and other.id != inventory_id:
            raise InventoryConflictError("Another inventory row already uses this item and location.")
        return self._replace(row, request)

    def _replace(self, row: Inventory, request: InventoryRequest) -> Inventory:
        for key, value in request.model_dump().items():
            setattr(row, key, value)
        updated = self._repository.update(row)
        if updated is None:
            raise InventoryNotFoundError(row.id)
        return updated

    def delete_inventory(self, inventory_id: int) -> None:
        if not self._repository.delete(inventory_id):
            raise InventoryNotFoundError(inventory_id)
