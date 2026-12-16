from dto.inventory.inventory_response import InventoryResponse
from entity.inventory import Inventory


class InventoryMapper:
    @staticmethod
    def to_dto(inventory: Inventory) -> InventoryResponse:
        return InventoryResponse.model_validate(inventory, from_attributes=True)
