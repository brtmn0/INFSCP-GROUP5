from typing import List, Annotated

from fastapi import APIRouter, Path, Body, Query

from dto.item.item_group_response import ItemGroupResponse
from dto.item.item_line_response import ItemLineResponse
from dto.item.item_request import ItemRequest
from dto.item.item_response import ItemResponse
from dto.item.item_type_response import ItemTypeResponse
from entity.item import Item
from mapper.item_group_mapper import ItemGroupMapper
from mapper.item_line_mapper import ItemLineMapper
from mapper.item_mapper import ItemMapper
from mapper.item_type_mapper import ItemTypeMapper
from routes.abstract_route import AbstractRoute
from service.interface.item_service_interface import ItemServiceInterface

class ItemRoutes(AbstractRoute):

    def __init__(self, item_service: ItemServiceInterface):
        self.__item_service = item_service

        self.__router = APIRouter(prefix="/items", tags=["items"])

    def map_routes(self) -> APIRouter:
        self.__router.add_api_route(
            path="/",
            endpoint=self.__get_all_items,
            methods=["GET"],
            summary="Get all items.",
            response_description="A list of all items.",
        )

        self.__router.add_api_route(
            path="/{item_id}",
            endpoint=self.__get_item_by_id,
            methods=["GET"],
            summary="Get an item by id.",
            response_description="A single item requested.",
        )

        self.__router.add_api_route(
            path="/{item_id}/item_line",
            endpoint=self.__get_item_line,
            methods=["GET"],
            summary="Get the item line of an item.",
            response_description="The item line the item belongs to.",
        )

        self.__router.add_api_route(
            path="/{item_id}/item_group",
            endpoint=self.__get_item_group,
            methods=["GET"],
            summary="Get the item group of an item.",
            response_description="The item group the item belongs to.",
        )

        self.__router.add_api_route(
            path="/{item_id}/item_type",
            endpoint=self.__get_item_type,
            methods=["GET"],
            summary="Get the item type of an item.",
            response_description="The item type the item belongs to.",
        )

        self.__router.add_api_route(
            path="/",
            endpoint=self.__create_item,
            methods=["POST"],
            status_code=201,
            summary="Create a new item.",
            response_description="The new created item.",
        )

        self.__router.add_api_route(
            path="/{item_id}",
            endpoint=self.__update_item,
            methods=["PUT"],
            summary="Update an item.",
            response_description="The updated item.",
        )

        self.__router.add_api_route(
            path="/{item_id}",
            endpoint=self.__delete_item,
            methods=["DELETE"],
            status_code=204,
            summary="Delete an item.",
            response_description="The item was deleted.",
        )

        return self.__router

    def __get_all_items(
            self,
            page: Annotated[int, Query(description="Page number", ge=1)] = 1,
    ) -> List[ItemResponse]:
        """
            Returns all the items.
        """
        items: List[Item] =  self.__item_service.get_all_items(page)
        if len(items) == 0:
            return []

        return [ItemMapper.to_dto(item) for item in items]

    def __get_item_by_id(self, item_id: Annotated[int, Path(description="Id of the item", ge=1)]) -> ItemResponse:
        """
            Returns a single item.

            Responds with **404** when no item has the given id.
        """
        item = self.__item_service.get_item_by_id(item_id)

        return ItemMapper.to_dto(item)

    def __get_item_line(self, item_id: Annotated[int, Path(description="Id of the item", ge=1)]) -> ItemLineResponse:
        """
            Returns the item line of an item.

            Responds with **404** when no item has the given id.
        """
        item_line = self.__item_service.get_item_line(item_id)

        return ItemLineMapper.to_dto(item_line)

    def __get_item_group(self, item_id: Annotated[int, Path(description="Id of the item", ge=1)]) -> ItemGroupResponse:
        """
            Returns the item group of an item.

            Responds with **404** when no item has the given id.
        """
        item_group = self.__item_service.get_item_group(item_id)

        return ItemGroupMapper.to_dto(item_group)

    def __get_item_type(self, item_id: Annotated[int, Path(description="Id of the item", ge=1)]) -> ItemTypeResponse:
        """
            Returns the item type of an item.

            Responds with **404** when no item has the given id.
        """
        item_type = self.__item_service.get_item_type(item_id)

        return ItemTypeMapper.to_dto(item_type)

    def __create_item(self, item: Annotated[ItemRequest, Body(description="The requested new item object", embed=True)]) -> ItemResponse:
        """
            Creates a new item.

            Responds with **404** when the item line, item group or item type does not exist.
        """
        new_item = self.__item_service.create_item(item)

        return ItemMapper.to_dto(new_item)

    def __update_item(
        self,
        item_id: Annotated[int, Path(description="Id of the item", ge=1)],
        item: Annotated[ItemRequest, Body(description="The new values of the item", embed=True)],
    ) -> ItemResponse:
        """
            Updates an existing item.

            Responds with **404** when no item has the given id,
            or when the item line, item group or item type does not exist.
        """
        updated_item = self.__item_service.update_item(item_id, item)

        return ItemMapper.to_dto(updated_item)

    def __delete_item(self, item_id: Annotated[int, Path(description="Id of the item", ge=1)]) -> None:
        """
            Deletes an item.

            Responds with **404** when no item has the given id.
        """
        self.__item_service.delete_item(item_id)
