from exceptions.not_found_error import NotFoundError


class ItemLineNotFoundError(NotFoundError):
    def __init__(self, item_line_id: int):
        super().__init__("ItemLine", item_line_id)
