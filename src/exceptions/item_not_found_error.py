from exceptions.not_found_error import NotFoundError


class ItemNotFoundError(NotFoundError):
    def __init__(self, item_id: int):
        super().__init__("Item", item_id)
