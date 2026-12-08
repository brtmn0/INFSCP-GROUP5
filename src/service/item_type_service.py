import logging
from datetime import datetime
from typing import List

from dto.item.item_type_request import ItemTypeRequest
from entity.item_type import ItemType
from exceptions.item_type_not_found_error import ItemTypeNotFoundError
from repository.interface.item_type_repository_interface import ItemTypeRepositoryInterface
from service.interface.item_type_service_interface import ItemTypeServiceInterface

logger = logging.getLogger(__name__)

class ItemTypeService(ItemTypeServiceInterface):

    def __init__(self, item_type_repository: ItemTypeRepositoryInterface) -> None:
        self.__item_type_repository = item_type_repository

    def get_all_item_types(self, page: int) -> List[ItemType]:
        offset = (page - 1) * 20
        items = self.__item_type_repository.get_all(offset, 20)
        logger.debug("Retrieved %d items", len(items))
        return items

    def get_item_type_by_id(self, item_type_id: int) -> ItemType:
        item = self.__item_type_repository.get_by_id(item_type_id)
        if item is None:
            raise ItemTypeNotFoundError(item_type_id)

        logger.debug("Retrieved item type with id %d", item_type_id)
        return item

    def create_item_type(self, item_type_request: ItemTypeRequest) -> ItemType:

        new_entity = ItemType(
            name= item_type_request.name,
            description= item_type_request.description,
            created_at=datetime.now(),
        )

        return self.__item_type_repository.create(new_entity)

    def update_item_type(self, item_type_id: int, item_type_request: ItemTypeRequest) -> ItemType:
        existing_item_type = self.__item_type_repository.get_by_id(item_type_id)
        if existing_item_type is None:
            raise ItemTypeNotFoundError(item_type_id)

        for key, value in item_type_request.model_dump().items():
            setattr(existing_item_type, key, value)

        updated_item_type = self.__item_type_repository.update(existing_item_type)
        if updated_item_type is None:
            logger.error("Something went wrong updating item type with id %d.", existing_item_type.id)
            raise ItemTypeNotFoundError(item_type_id)

        logger.debug("Updated item type with id %d", existing_item_type.id)
        return updated_item_type

    def delete_item_type(self, item_type_id: int) -> bool:
        result = self.__item_type_repository.delete(item_type_id)
        if result is None or result is False:
            raise ItemTypeNotFoundError(item_type_id)

        logger.debug("Deleted item type with id %d", item_type_id)
        return True