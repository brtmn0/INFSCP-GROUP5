from dto.item.item_type_response import ItemTypeResponse
from entity.item_type import ItemType


class ItemTypeMapper:

    @staticmethod
    def to_dto(entity: ItemType) -> ItemTypeResponse:
        return ItemTypeResponse(
            id=entity.id,
            name=entity.name,
            description=entity.description,
        )
