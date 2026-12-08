from abc import ABC, abstractmethod

from dto.item.item_request import ItemRequest
from entity.item import Item
from entity.item_group import ItemGroup
from entity.item_line import ItemLine
from entity.item_type import ItemType


class ItemServiceInterface(ABC):

    @abstractmethod
    def get_all_items(self, page: int) -> list[Item]:
        """
            Retrieves all the items

            Parameters:
                page (int): The page number

            Returns:
                items list[Item]: List of all the items
        """
        pass

    @abstractmethod
    def get_item_inventory(self):
        pass

    @abstractmethod
    def get_item_by_id(self, item_id: int) -> Item:
        """
            Retrieves a warehouse by its id

            Parameters:
                item_id (int): The item id

            Returns:
                item Item: The item

            Raises:
                ItemNotFoundException: If the item was not found
        """
        pass

    @abstractmethod
    def update_item(self, item_id: int, item_request: ItemRequest) -> Item:
        """
            Updates an existing item

            Parameters:
                item_id (int): The item id to update
                item_request (ItemRequest): The item fields to update

            Returns:
                item Item: The updated item

            Raises:
                ItemNotFoundException: If the item was not found
        """
        pass

    @abstractmethod
    def create_item(self, item_request: ItemRequest) -> Item:
        """
            Creates a new item

            Parameters:
                item_request (ItemRequest): The item to create

            Returns:
                item Item: The created item
        """
        pass

    @abstractmethod
    def delete_item(self, item_id: int) -> bool:
        """
            Deletes an existing item

            Parameters:
                item_id (int): The item id

            Returns:
                bool: True if the item was successfully deleted otherwise False

            Raises:
                ItemNotFoundException: If the warehouse was not found
        """
        pass

    @abstractmethod
    def get_item_line(self, item_id: int) -> ItemLine:
        """
            Retrieves the item line of an item

            Parameters:
                item_id (int): The item id

            Returns:
                item line ItemLine: The item line the item belongs to

            Raises:
                ItemNotFoundException: If the item was not found
        """
        pass

    @abstractmethod
    def get_item_group(self, item_id: int) -> ItemGroup:
        """
            Retrieves the item group of an item

            Parameters:
                item_id (int): The item id

            Returns:
                item group ItemGroup: The item group the item belongs to

            Raises:
                ItemNotFoundException: If the item was not found
        """
        pass

    @abstractmethod
    def get_item_type(self, item_id: int) -> ItemType:
        """
            Retrieves the item type of an item

            Parameters:
                item_id (int): The item id

            Returns:
                item type ItemType: The item type the item belongs to

            Raises:
                ItemNotFoundException: If the item was not found
        """
        pass

