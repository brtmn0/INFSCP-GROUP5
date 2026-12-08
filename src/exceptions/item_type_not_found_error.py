from exceptions.not_found_error import NotFoundError


class ItemTypeNotFoundError(NotFoundError):
    def __init__(self, item_type_id: int):
        super().__init__("ItemType", item_type_id)
