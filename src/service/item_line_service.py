import logging
from datetime import datetime
from typing import List

from dto.item.item_line_request import ItemLineRequest
from entity.item_line import ItemLine
from exceptions.item_line_not_found_error import ItemLineNotFoundError
from repository.interface.item_line_repository_interface import ItemLineRepositoryInterface
from service.interface.item_line_service_interface import ItemLineServiceInterface

logger = logging.getLogger(__name__)

class ItemLineService(ItemLineServiceInterface):

    def __init__(self, item_line_repository: ItemLineRepositoryInterface) -> None:
        self.__item_line_repository = item_line_repository

    def get_all_item_lines(self, page: int) -> List[ItemLine]:
        offset = (page - 1) * 20
        items = self.__item_line_repository.get_all(offset, 20)
        logger.debug("Retrieved %d items", len(items))
        return items

    def get_item_line_by_id(self, item_line_id: int) -> ItemLine:
        item = self.__item_line_repository.get_by_id(item_line_id)
        if item is None:
            raise ItemLineNotFoundError(item_line_id)

        logger.debug("Retrieved item line with id %d", item_line_id)
        return item

    def create_item_line(self, item_line_request: ItemLineRequest) -> ItemLine:

        new_entity = ItemLine(
            name= item_line_request.name,
            description= item_line_request.description,
            created_at=datetime.now(),
        )

        return self.__item_line_repository.create(new_entity)

    def update_item_line(self, item_line_id: int, item_line_request: ItemLineRequest) -> ItemLine:
        existing_item_line = self.__item_line_repository.get_by_id(item_line_id)
        if existing_item_line is None:
            raise ItemLineNotFoundError(item_line_id)

        for key, value in item_line_request.model_dump().items():
            setattr(existing_item_line, key, value)

        updated_item_line = self.__item_line_repository.update(existing_item_line)
        if updated_item_line is None:
            logger.error("Something went wrong updating item line with id %d.", existing_item_line.id)
            raise ItemLineNotFoundError(item_line_id)

        logger.debug("Updated item line with id %d", existing_item_line.id)
        return updated_item_line

    def delete_item_line(self, item_line_id: int) -> bool:
        result = self.__item_line_repository.delete(item_line_id)
        if result is None or result is False:
            raise ItemLineNotFoundError(item_line_id)

        logger.debug("Deleted item line with id %d", item_line_id)
        return True