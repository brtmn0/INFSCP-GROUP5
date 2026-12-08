from abc import ABC, abstractmethod
from typing import List

from dto.item.item_type_request import ItemTypeRequest
from entity.item_type import ItemType


class ItemTypeServiceInterface(ABC):

    @abstractmethod
    def get_all_item_types(self, page: int) -> List[ItemType]:
        """
            Retrieves all the item types

            Parameters:
               page (int): The page number

            Returns:
               items list[Item]: List of all the item types
        """
        pass

    @abstractmethod
    def get_item_type_by_id(self, item_type_id: int) -> ItemType:
        """
            Retrieves an item type by its id

            Parameters:
                item_type_id (int): The item types id

            Returns:
                item type ItemType: The item type

            Raises:
                ItemTypeNotFoundException: If the item type was not found
        """
        pass

    @abstractmethod
    def create_item_type(self, item_type_request: ItemTypeRequest) -> ItemType:
        """
            Creates a new item type

            Parameters:
                item_type_request (ItemTypeRequest): The item type to create

            Returns:
                item type ItemType: The created item type
        """
        pass

    @abstractmethod
    def update_item_type(self, item_type_id: int, item_type_request: ItemTypeRequest) -> ItemType:
        """
            Updates an existing item type

            Parameters:
                item_type_id (int): The item type id to update
                item_type_request (ItemTypeRequest): The item type fields to update

            Returns:
                item type ItemType: The updated item type

            Raises:
                ItemTypeNotFoundException: If the item type was not found
        """
        pass

    @abstractmethod
    def delete_item_type(self, item_type_id: int) -> bool:
        """
            Deletes an existing item type

            Parameters:
                item_type_id (int): The item type id

            Returns:
                bool: True if the item was successfully deleted otherwise False

            Raises:
                ItemTypeNotFoundException: If the item type was not found
        """
        pass