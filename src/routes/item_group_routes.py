from typing import List, Annotated

from fastapi import APIRouter, Path, Body, Query

from dto.item.item_group_request import ItemGroupRequest
from dto.item.item_group_response import ItemGroupResponse
from entity.item_group import ItemGroup
from mapper.item_group_mapper import ItemGroupMapper
from routes.abstract_route import AbstractRoute
from service.interface.item_group_service_interface import ItemGroupServiceInterface

class ItemGroupRoutes(AbstractRoute):

    def __init__(self, item_group_service: ItemGroupServiceInterface):
        self.__item_group_service = item_group_service

        self.__router = APIRouter(prefix="/item_groups", tags=["item_groups"])

    def map_routes(self) -> APIRouter:
        self.__router.add_api_route(
            path="/",
            endpoint=self.__get_all_item_groups,
            methods=["GET"],
            summary="Get all item groups.",
            response_description="A list of all item groups.",
        )

        self.__router.add_api_route(
            path="/{item_group_id}",
            endpoint=self.__get_item_group_by_id,
            methods=["GET"],
            summary="Get an item group by id.",
            response_description="A single item group requested.",
        )

        self.__router.add_api_route(
            path="/",
            endpoint=self.__create_item_group,
            methods=["POST"],
            status_code=201,
            summary="Create a new item group.",
            response_description="The new created item group.",
        )

        self.__router.add_api_route(
            path="/{item_group_id}",
            endpoint=self.__update_item_group,
            methods=["PUT"],
            summary="Update an item group.",
            response_description="The updated item group.",
        )

        self.__router.add_api_route(
            path="/{item_group_id}",
            endpoint=self.__delete_item_group,
            methods=["DELETE"],
            status_code=204,
            summary="Delete an item group.",
            response_description="The item group was deleted.",
        )

        return self.__router

    def __get_all_item_groups(
            self,
            page: Annotated[int, Query(description="Page number", ge=1)] = 1,
    ) -> List[ItemGroupResponse]:
        """
            Returns all the item groups.
        """
        item_groups: List[ItemGroup] =  self.__item_group_service.get_all_item_groups(page)
        if len(item_groups) == 0:
            return []

        return [ItemGroupMapper.to_dto(item_group) for item_group in item_groups]

    def __get_item_group_by_id(self, item_group_id: Annotated[int, Path(description="Id of the item group", ge=1)]) -> ItemGroupResponse:
        """
            Returns a single item group.

            Responds with **404** when no item group has the given id.
        """
        item_group = self.__item_group_service.get_item_group_by_id(item_group_id)

        return ItemGroupMapper.to_dto(item_group)

    def __create_item_group(self, item_group: Annotated[ItemGroupRequest, Body(description="The requested new item group object", embed=True)]) -> ItemGroupResponse:
        """
            Creates a new item group.
        """
        new_item_group = self.__item_group_service.create_item_group(item_group)

        return ItemGroupMapper.to_dto(new_item_group)

    def __update_item_group(
        self,
        item_group_id: Annotated[int, Path(description="Id of the item group", ge=1)],
        item_group: Annotated[ItemGroupRequest, Body(description="The new values of the item group", embed=True)],
    ) -> ItemGroupResponse:
        """
            Updates an existing item group.

            Responds with **404** when no item group has the given id.
        """
        updated_item_group = self.__item_group_service.update_item_group(item_group_id, item_group)

        return ItemGroupMapper.to_dto(updated_item_group)

    def __delete_item_group(self, item_group_id: Annotated[int, Path(description="Id of the item group", ge=1)]) -> None:
        """
            Deletes an item group.

            Responds with **404** when no item group has the given id.
        """
        self.__item_group_service.delete_item_group(item_group_id)
