import logging
from datetime import datetime
from typing import List

from dto.item.item_group_request import ItemGroupRequest
from entity.item_group import ItemGroup
from exceptions.item_group_not_found_error import ItemGroupNotFoundError
from repository.interface.item_group_repository_interface import ItemGroupRepositoryInterface
from service.interface.item_group_service_interface import ItemGroupServiceInterface

logger = logging.getLogger(__name__)

class ItemGroupService(ItemGroupServiceInterface):

    def __init__(self, item_group_repository: ItemGroupRepositoryInterface) -> None:
        self.__item_group_repository = item_group_repository

    def get_all_item_groups(self, page: int) -> List[ItemGroup]:
        offset = (page - 1) * 20
        items = self.__item_group_repository.get_all(offset, 20)
        logger.debug("Retrieved %d items", len(items))
        return items

    def get_item_group_by_id(self, item_group_id: int) -> ItemGroup:
        item = self.__item_group_repository.get_by_id(item_group_id)
        if item is None:
            raise ItemGroupNotFoundError(item_group_id)

        logger.debug("Retrieved item group with id %d", item_group_id)
        return item

    def create_item_group(self, item_group_request: ItemGroupRequest) -> ItemGroup:

        new_entity = ItemGroup(
            name= item_group_request.name,
            description= item_group_request.description,
            created_at=datetime.now(),
        )

        return self.__item_group_repository.create(new_entity)

    def update_item_group(self, item_group_id: int, item_group_request: ItemGroupRequest) -> ItemGroup:
        existing_item_group = self.__item_group_repository.get_by_id(item_group_id)
        if existing_item_group is None:
            raise ItemGroupNotFoundError(item_group_id)

        for key, value in item_group_request.model_dump().items():
            setattr(existing_item_group, key, value)

        updated_item_group = self.__item_group_repository.update(existing_item_group)
        if updated_item_group is None:
            logger.error("Something went wrong updating item group with id %d.", existing_item_group.id)
            raise ItemGroupNotFoundError(item_group_id)

        logger.debug("Updated item group with id %d", existing_item_group.id)
        return updated_item_group

    def delete_item_group(self, item_group_id: int) -> bool:
        result = self.__item_group_repository.delete(item_group_id)
        if result is None or result is False:
            raise ItemGroupNotFoundError(item_group_id)

        logger.debug("Deleted item group with id %d", item_group_id)
        return True