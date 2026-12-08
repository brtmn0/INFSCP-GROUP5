from dto.item.item_group_response import ItemGroupResponse
from entity.item_group import ItemGroup


class ItemGroupMapper:

    @staticmethod
    def to_dto(entity: ItemGroup) -> ItemGroupResponse:
        return ItemGroupResponse(
            id=entity.id,
            name=entity.name,
            description=entity.description,
        )
