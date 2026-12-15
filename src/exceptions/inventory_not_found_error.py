from exceptions.not_found_error import NotFoundError


class InventoryNotFoundError(NotFoundError):
    def __init__(self, inventory_id: int):
        super().__init__("Inventory", inventory_id)
