import logging
from datetime import datetime

from dto.item.item_request import ItemRequest
from entity.item import Item
from entity.item_group import ItemGroup
from entity.item_line import ItemLine
from entity.item_type import ItemType
from exceptions.item_not_found_error import ItemNotFoundError
from repository.interface.item_repository_interface import ItemRepositoryInterface
from service.interface.item_group_service_interface import ItemGroupServiceInterface
from service.interface.item_line_service_interface import ItemLineServiceInterface
from service.interface.item_service_interface import ItemServiceInterface
from service.interface.item_type_service_interface import ItemTypeServiceInterface

logger = logging.getLogger(__name__)

class ItemService(ItemServiceInterface):

    def __init__(
        self,
        item_repository: ItemRepositoryInterface,
        item_line_service: ItemLineServiceInterface,
        item_group_service: ItemGroupServiceInterface,
        item_type_service: ItemTypeServiceInterface,
    ):
        self.__item_repository = item_repository
        self.__item_line_service = item_line_service
        self.__item_group_service = item_group_service
        self.__item_type_service = item_type_service

    def get_item_inventory(self):
        pass

    def get_all_items(self, page: int) -> list[Item]:
        offset = (page - 1) * 20
        items = self.__item_repository.get_all(offset, 20)
        logger.debug("Retrieved %d items", len(items))
        return items

    def get_item_by_id(self, item_id: int) -> Item:
        item = self.__item_repository.get_by_id(item_id)
        if item is None:
            raise ItemNotFoundError(item_id)

        logger.debug("Retrieved item with id %d", item_id)
        return item

    def get_item_line(self, item_id: int) -> ItemLine:
        item = self.get_item_by_id(item_id)

        return self.__item_line_service.get_item_line_by_id(item.item_line_id)

    def get_item_group(self, item_id: int) -> ItemGroup:
        item = self.get_item_by_id(item_id)

        return self.__item_group_service.get_item_group_by_id(item.item_group_id)

    def get_item_type(self, item_id: int) -> ItemType:
        item = self.get_item_by_id(item_id)

        return self.__item_type_service.get_item_type_by_id(item.item_type_id)

    def update_item(self, item_id: int, item_request: ItemRequest) -> Item:
        existing_item = self.__item_repository.get_by_id(item_id)
        if existing_item is None:
            raise ItemNotFoundError(item_id)

        self.__check_references_exist(item_request)

        for key, value in item_request.model_dump().items():
            setattr(existing_item, key, value)

        updated_item = self.__item_repository.update(existing_item)
        if updated_item is None:
            logger.error("Something went wrong updating item with id %d.", existing_item.id)
            raise ItemNotFoundError(item_id)

        logger.debug("Updated item with id %d", existing_item.id)
        return updated_item

    def create_item(self, item_request: ItemRequest) -> Item:
        self.__check_references_exist(item_request)

        new_item = Item(
            **item_request.model_dump(),
            created_at=datetime.now(),
        )

        item = self.__item_repository.create(new_item)
        logger.debug("Created item with id %d", item.id)
        return item

    def delete_item(self, item_id: int) -> bool:
        result = self.__item_repository.delete(item_id)
        if result is None or result is False:
            raise ItemNotFoundError(item_id)

        logger.debug("Deleted item with id %d", item_id)
        return True

    def __check_references_exist(self, item_request: ItemRequest) -> None:
        """Raises the matching not found error when the item line, group or type does not exist."""
        self.__item_line_service.get_item_line_by_id(item_request.item_line_id)
        self.__item_group_service.get_item_group_by_id(item_request.item_group_id)
        self.__item_type_service.get_item_type_by_id(item_request.item_type_id)
