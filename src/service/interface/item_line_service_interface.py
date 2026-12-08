from abc import ABC, abstractmethod
from typing import List

from dto.item.item_line_request import ItemLineRequest
from entity.item_line import ItemLine


class ItemLineServiceInterface(ABC):

    @abstractmethod
    def get_all_item_lines(self, page: int) -> List[ItemLine]:
        """
            Retrieves all the item lines

            Parameters:
               page (int): The page number

            Returns:
               items list[Item]: List of all the item lines
        """
        pass

    @abstractmethod
    def get_item_line_by_id(self, item_line_id: int) -> ItemLine:
        """
            Retrieves an item line by its id

            Parameters:
                item_line_id (int): The item lines id

            Returns:
                item line ItemLine: The item line

            Raises:
                ItemLineNotFoundException: If the item line was not found
        """
        pass

    @abstractmethod
    def create_item_line(self, item_line_request: ItemLineRequest) -> ItemLine:
        """
            Creates a new item line

            Parameters:
                item_line_request (ItemLineRequest): The item line to create

            Returns:
                item line ItemLine: The created item line
        """
        pass

    @abstractmethod
    def update_item_line(self, item_line_id: int, item_line_request: ItemLineRequest) -> ItemLine:
        """
            Updates an existing item line

            Parameters:
                item_line_id (int): The item line id to update
                item_line_request (ItemLineRequest): The item line fields to update

            Returns:
                item line ItemLine: The updated item line

            Raises:
                ItemLineNotFoundException: If the item line was not found
        """
        pass

    @abstractmethod
    def delete_item_line(self, item_line_id: int) -> bool:
        """
            Deletes an existing item line

            Parameters:
                item_line_id (int): The item line id

            Returns:
                bool: True if the item was successfully deleted otherwise False

            Raises:
                ItemLineNotFoundException: If the item line was not found
        """
        pass