from typing import List, Annotated

from fastapi import APIRouter, Path, Body, Query

from dto.item.item_line_request import ItemLineRequest
from dto.item.item_line_response import ItemLineResponse
from entity.item_line import ItemLine
from mapper.item_line_mapper import ItemLineMapper
from routes.abstract_route import AbstractRoute
from service.interface.item_line_service_interface import ItemLineServiceInterface

class ItemLineRoutes(AbstractRoute):

    def __init__(self, item_line_service: ItemLineServiceInterface):
        self.__item_line_service = item_line_service

        self.__router = APIRouter(prefix="/item_lines", tags=["item_lines"])

    def map_routes(self) -> APIRouter:
        self.__router.add_api_route(
            path="/",
            endpoint=self.__get_all_item_lines,
            methods=["GET"],
            summary="Get all item lines.",
            response_description="A list of all item lines.",
        )

        self.__router.add_api_route(
            path="/{item_line_id}",
            endpoint=self.__get_item_line_by_id,
            methods=["GET"],
            summary="Get an item line by id.",
            response_description="A single item line requested.",
        )

        self.__router.add_api_route(
            path="/",
            endpoint=self.__create_item_line,
            methods=["POST"],
            status_code=201,
            summary="Create a new item line.",
            response_description="The new created item line.",
        )

        self.__router.add_api_route(
            path="/{item_line_id}",
            endpoint=self.__update_item_line,
            methods=["PUT"],
            summary="Update an item line.",
            response_description="The updated item line.",
        )

        self.__router.add_api_route(
            path="/{item_line_id}",
            endpoint=self.__delete_item_line,
            methods=["DELETE"],
            status_code=204,
            summary="Delete an item line.",
            response_description="The item line was deleted.",
        )

        return self.__router

    def __get_all_item_lines(
            self,
            page: Annotated[int, Query(description="Page number", ge=1)] = 1,
    ) -> List[ItemLineResponse]:
        """
            Returns all the item lines.
        """
        item_lines: List[ItemLine] =  self.__item_line_service.get_all_item_lines(page)
        if len(item_lines) == 0:
            return []

        return [ItemLineMapper.to_dto(item_line) for item_line in item_lines]

    def __get_item_line_by_id(self, item_line_id: Annotated[int, Path(description="Id of the item line", ge=1)]) -> ItemLineResponse:
        """
            Returns a single item line.

            Responds with **404** when no item line has the given id.
        """
        item_line = self.__item_line_service.get_item_line_by_id(item_line_id)

        return ItemLineMapper.to_dto(item_line)

    def __create_item_line(self, item_line: Annotated[ItemLineRequest, Body(description="The requested new item line object", embed=True)]) -> ItemLineResponse:
        """
            Creates a new item line.
        """
        new_item_line = self.__item_line_service.create_item_line(item_line)

        return ItemLineMapper.to_dto(new_item_line)

    def __update_item_line(
        self,
        item_line_id: Annotated[int, Path(description="Id of the item line", ge=1)],
        item_line: Annotated[ItemLineRequest, Body(description="The new values of the item line", embed=True)],
    ) -> ItemLineResponse:
        """
            Updates an existing item line.

            Responds with **404** when no item line has the given id.
        """
        updated_item_line = self.__item_line_service.update_item_line(item_line_id, item_line)

        return ItemLineMapper.to_dto(updated_item_line)

    def __delete_item_line(self, item_line_id: Annotated[int, Path(description="Id of the item line", ge=1)]) -> None:
        """
            Deletes an item line.

            Responds with **404** when no item line has the given id.
        """
        self.__item_line_service.delete_item_line(item_line_id)
