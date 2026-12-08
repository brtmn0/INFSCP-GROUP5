from exceptions.not_found_error import NotFoundError


class ItemGroupNotFoundError(NotFoundError):
    def __init__(self, item_group_id: int):
        super().__init__("ItemGroup", item_group_id)
