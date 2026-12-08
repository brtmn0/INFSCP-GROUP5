from dto.item.item_line_response import ItemLineResponse
from entity.item_line import ItemLine


class ItemLineMapper:

    @staticmethod
    def to_dto(entity: ItemLine) -> ItemLineResponse:
        return ItemLineResponse(
            id=entity.id,
            name=entity.name,
            description=entity.description,
        )
