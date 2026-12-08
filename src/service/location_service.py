import logging
from datetime import datetime

from dto.location.location_request import LocationRequest
from entity.location import Location
from exceptions.location_not_found_error import LocationNotFoundError
from repository.interface.location_repository_interface import LocationRepositoryInterface
from service.interface.location_service_interface import LocationServiceInterface
from service.interface.warehouse_service_interface import WarehouseServiceInterface

logger = logging.getLogger(__name__)


class LocationService(LocationServiceInterface):

    def __init__(
        self,
        location_repository: LocationRepositoryInterface,
        warehouse_service: WarehouseServiceInterface,
    ):
        self.__location_repository = location_repository
        self.__warehouse_service = warehouse_service

    def get_all_locations(self, page: int) -> list[Location]:
        offset = (page - 1) * 20
        locations = self.__location_repository.get_all(offset, 20)
        logger.debug("Retrieved %d locations", len(locations))
        return locations

    def get_location_by_id(self, location_id: int) -> Location:
        location = self.__location_repository.get_by_id(location_id)
        if location is None:
            raise LocationNotFoundError(location_id)
        return location

    def get_locations_by_warehouse(self, warehouse_id: int) -> list[Location]:
        self.__warehouse_service.get_warehouse_by_id(warehouse_id)
        return self.__location_repository.get_all_by_warehouse(warehouse_id)

    def create_location(self, location_request: LocationRequest) -> Location:
        self.__warehouse_service.get_warehouse_by_id(location_request.warehouse_id)
        new_location = Location(
            **location_request.model_dump(),
            created_at=datetime.now(),
        )
        location = self.__location_repository.create(new_location)
        logger.debug("Created location with id %d", location.id)
        return location

    def update_location(self, location_id: int, location_request: LocationRequest) -> Location:
        existing_location = self.__location_repository.get_by_id(location_id)
        if existing_location is None:
            raise LocationNotFoundError(location_id)

        self.__warehouse_service.get_warehouse_by_id(location_request.warehouse_id)
        for key, value in location_request.model_dump().items():
            setattr(existing_location, key, value)

        updated_location = self.__location_repository.update(existing_location)
        if updated_location is None:
            raise LocationNotFoundError(location_id)
        return updated_location

    def delete_location(self, location_id: int) -> bool:
        result = self.__location_repository.delete(location_id)
        if result is None or result is False:
            raise LocationNotFoundError(location_id)
        logger.debug("Deleted location with id %d", location_id)
        return True
