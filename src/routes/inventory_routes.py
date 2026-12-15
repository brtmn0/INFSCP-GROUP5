from typing import Annotated

from fastapi import APIRouter, Body, Path, Query, Response

from dto.error_response import ErrorResponse
from dto.inventory.inventory_request import InventoryRequest
from dto.inventory.inventory_response import InventoryResponse
from mapper.inventory_mapper import InventoryMapper
from routes.abstract_route import AbstractRoute
from service.interface.inventory_service_interface import InventoryServiceInterface

RowId = Annotated[int, Path(ge=1, le=2147483647)]
InventoryBody = Annotated[InventoryRequest, Body(embed=True)]


class InventoryRoutes(AbstractRoute):
    def __init__(self, service: InventoryServiceInterface):
        self._service = service

    def map_routes(self) -> APIRouter:
        router = APIRouter(tags=["inventories"], responses={404: {"model": ErrorResponse}})
        router.add_api_route("/inventories/", self.get_all_inventories, methods=["GET"])
        router.add_api_route("/inventories/{inventory_id}", self.get_inventory_by_id, methods=["GET"])
        router.add_api_route("/items/{item_id}/inventory", self.get_inventories_for_item, methods=["GET"])
        router.add_api_route(
            "/inventories/", self.create_inventory, methods=["POST"], status_code=201,
            responses={200: {"model": InventoryResponse, "description": "Existing pair updated"},
                       409: {"model": ErrorResponse}},
        )
        router.add_api_route(
            "/inventories/{inventory_id}", self.update_inventory, methods=["PUT"],
            responses={409: {"model": ErrorResponse}},
        )
        router.add_api_route(
            "/inventories/{inventory_id}", self.delete_inventory, methods=["DELETE"], status_code=204,
        )
        return router

    def get_all_inventories(self, page: Annotated[int, Query(ge=1)] = 1) -> list[InventoryResponse]:
        return [InventoryMapper.to_dto(row) for row in self._service.get_all_inventories(page)]

    def get_inventory_by_id(self, inventory_id: RowId) -> InventoryResponse:
        return InventoryMapper.to_dto(self._service.get_inventory_by_id(inventory_id))

    def get_inventories_for_item(self, item_id: RowId) -> list[InventoryResponse]:
        return [InventoryMapper.to_dto(row) for row in self._service.get_inventories_for_item(item_id)]

    def create_inventory(self, inventory: InventoryBody, response: Response) -> InventoryResponse:
        """Create a row or replace the quantities for an existing item and location."""
        row, created = self._service.create_inventory(inventory)
        if not created:
            response.status_code = 200
        return InventoryMapper.to_dto(row)

    def update_inventory(self, inventory_id: RowId, inventory: InventoryBody) -> InventoryResponse:
        return InventoryMapper.to_dto(self._service.update_inventory(inventory_id, inventory))

    def delete_inventory(self, inventory_id: RowId) -> None:
        self._service.delete_inventory(inventory_id)
