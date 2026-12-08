from abc import ABC, abstractmethod
from typing import List

from dto.item.item_group_request import ItemGroupRequest
from entity.item_group import ItemGroup


class ItemGroupServiceInterface(ABC):

    @abstractmethod
    def get_all_item_groups(self, page: int) -> List[ItemGroup]:
        """
            Retrieves all the item groups

            Parameters:
               page (int): The page number

            Returns:
               items list[Item]: List of all the item groups
        """
        pass

    @abstractmethod
    def get_item_group_by_id(self, item_group_id: int) -> ItemGroup:
        """
            Retrieves an item group by its id

            Parameters:
                item_group_id (int): The item groups id

            Returns:
                item group ItemGroup: The item group

            Raises:
                ItemGroupNotFoundException: If the item group was not found
        """
        pass

    @abstractmethod
    def create_item_group(self, item_group_request: ItemGroupRequest) -> ItemGroup:
        """
            Creates a new item group

            Parameters:
                item_group_request (ItemGroupRequest): The item group to create

            Returns:
                item group ItemGroup: The created item group
        """
        pass

    @abstractmethod
    def update_item_group(self, item_group_id: int, item_group_request: ItemGroupRequest) -> ItemGroup:
        """
            Updates an existing item group

            Parameters:
                item_group_id (int): The item group id to update
                item_group_request (ItemGroupRequest): The item group fields to update

            Returns:
                item group ItemGroup: The updated item group

            Raises:
                ItemGroupNotFoundException: If the item group was not found
        """
        pass

    @abstractmethod
    def delete_item_group(self, item_group_id: int) -> bool:
        """
            Deletes an existing item group

            Parameters:
                item_group_id (int): The item group id

            Returns:
                bool: True if the item was successfully deleted otherwise False

            Raises:
                ItemGroupNotFoundException: If the item group was not found
        """
        pass