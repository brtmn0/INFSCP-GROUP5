from typing import List, Annotated

from fastapi import APIRouter, Path, Body, Query

from dto.item.item_type_request import ItemTypeRequest
from dto.item.item_type_response import ItemTypeResponse
from entity.item_type import ItemType
from mapper.item_type_mapper import ItemTypeMapper
from routes.abstract_route import AbstractRoute
from service.interface.item_type_service_interface import ItemTypeServiceInterface

class ItemTypeRoutes(AbstractRoute):

    def __init__(self, item_type_service: ItemTypeServiceInterface):
        self.__item_type_service = item_type_service

        self.__router = APIRouter(prefix="/item_types", tags=["item_types"])

    def map_routes(self) -> APIRouter:
        self.__router.add_api_route(
            path="/",
            endpoint=self.__get_all_item_types,
            methods=["GET"],
            summary="Get all item types.",
            response_description="A list of all item types.",
        )

        self.__router.add_api_route(
            path="/{item_type_id}",
            endpoint=self.__get_item_type_by_id,
            methods=["GET"],
            summary="Get an item type by id.",
            response_description="A single item type requested.",
        )

        self.__router.add_api_route(
            path="/",
            endpoint=self.__create_item_type,
            methods=["POST"],
            status_code=201,
            summary="Create a new item type.",
            response_description="The new created item type.",
        )

        self.__router.add_api_route(
            path="/{item_type_id}",
            endpoint=self.__update_item_type,
            methods=["PUT"],
            summary="Update an item type.",
            response_description="The updated item type.",
        )

        self.__router.add_api_route(
            path="/{item_type_id}",
            endpoint=self.__delete_item_type,
            methods=["DELETE"],
            status_code=204,
            summary="Delete an item type.",
            response_description="The item type was deleted.",
        )

        return self.__router

    def __get_all_item_types(
            self,
            page: Annotated[int, Query(description="Page number", ge=1)] = 1,
    ) -> List[ItemTypeResponse]:
        """
            Returns all the item types.
        """
        item_types: List[ItemType] =  self.__item_type_service.get_all_item_types(page)
        if len(item_types) == 0:
            return []

        return [ItemTypeMapper.to_dto(item_type) for item_type in item_types]

    def __get_item_type_by_id(self, item_type_id: Annotated[int, Path(description="Id of the item type", ge=1)]) -> ItemTypeResponse:
        """
            Returns a single item type.

            Responds with **404** when no item type has the given id.
        """
        item_type = self.__item_type_service.get_item_type_by_id(item_type_id)

        return ItemTypeMapper.to_dto(item_type)

    def __create_item_type(self, item_type: Annotated[ItemTypeRequest, Body(description="The requested new item type object", embed=True)]) -> ItemTypeResponse:
        """
            Creates a new item type.
        """
        new_item_type = self.__item_type_service.create_item_type(item_type)

        return ItemTypeMapper.to_dto(new_item_type)

    def __update_item_type(
        self,
        item_type_id: Annotated[int, Path(description="Id of the item type", ge=1)],
        item_type: Annotated[ItemTypeRequest, Body(description="The new values of the item type", embed=True)],
    ) -> ItemTypeResponse:
        """
            Updates an existing item type.

            Responds with **404** when no item type has the given id.
        """
        updated_item_type = self.__item_type_service.update_item_type(item_type_id, item_type)

        return ItemTypeMapper.to_dto(updated_item_type)

    def __delete_item_type(self, item_type_id: Annotated[int, Path(description="Id of the item type", ge=1)]) -> None:
        """
            Deletes an item type.

            Responds with **404** when no item type has the given id.
        """
        self.__item_type_service.delete_item_type(item_type_id)
