from typing import Annotated, List

from fastapi import APIRouter, Body, Path, Query

from dto.error_response import ErrorResponse
from dto.location.location_request import LocationRequest
from dto.location.location_response import LocationResponse
from mapper.location_mapper import LocationMapper
from routes.abstract_route import AbstractRoute
from service.interface.location_service_interface import LocationServiceInterface


class LocationRoutes(AbstractRoute):

    def __init__(self, location_service: LocationServiceInterface):
        self.__location_service = location_service
        self.__router = APIRouter(tags=["locations"])

    def map_routes(self) -> APIRouter:
        self.__router.add_api_route(
            "/locations/",
            self.__get_all_locations,
            methods=["GET"],
            summary="Get all locations.",
            response_description="A paginated list of locations.",
        )
        self.__router.add_api_route(
            "/locations/{location_id}",
            self.__get_location_by_id,
            methods=["GET"],
            responses={404: {"model": ErrorResponse, "description": "Location not found."}},
        )
        self.__router.add_api_route(
            "/locations/",
            self.__create_location,
            methods=["POST"],
            status_code=201,
        )
        self.__router.add_api_route(
            "/locations/{location_id}",
            self.__update_location,
            methods=["PUT"],
            responses={404: {"model": ErrorResponse, "description": "Location not found."}},
        )
        self.__router.add_api_route(
            "/locations/{location_id}",
            self.__delete_location,
            methods=["DELETE"],
            status_code=204,
            responses={404: {"model": ErrorResponse, "description": "Location not found."}},
        )
        self.__router.add_api_route(
            "/warehouses/{warehouse_id}/locations",
            self.__get_locations_by_warehouse,
            methods=["GET"],
            responses={404: {"model": ErrorResponse, "description": "Warehouse not found."}},
        )
        return self.__router

    def __get_all_locations(
        self,
        page: Annotated[int, Query(description="Page number", ge=1)] = 1,
    ) -> List[LocationResponse]:
        locations = self.__location_service.get_all_locations(page)
        return [LocationMapper.to_dto(location) for location in locations]

    def __get_location_by_id(
        self,
        location_id: Annotated[int, Path(description="Id of the location", ge=1)],
    ) -> LocationResponse:
        return LocationMapper.to_dto(self.__location_service.get_location_by_id(location_id))

    def __get_locations_by_warehouse(
        self,
        warehouse_id: Annotated[int, Path(description="Id of the warehouse", ge=1)],
    ) -> List[LocationResponse]:
        locations = self.__location_service.get_locations_by_warehouse(warehouse_id)
        return [LocationMapper.to_dto(location) for location in locations]

    def __create_location(
        self,
        location: Annotated[LocationRequest, Body(description="The requested new location object", embed=True)],
    ) -> LocationResponse:
        return LocationMapper.to_dto(self.__location_service.create_location(location))

    def __update_location(
        self,
        location_id: Annotated[int, Path(description="Id of the location", ge=1)],
        location: Annotated[LocationRequest, Body(description="The new values of the location", embed=True)],
    ) -> LocationResponse:
        return LocationMapper.to_dto(self.__location_service.update_location(location_id, location))

    def __delete_location(
        self,
        location_id: Annotated[int, Path(description="Id of the location", ge=1)],
    ) -> None:
        self.__location_service.delete_location(location_id)
