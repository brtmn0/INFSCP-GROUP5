from abc import ABC, abstractmethod

from dto.location.location_request import LocationRequest
from entity.location import Location


class LocationServiceInterface(ABC):

    @abstractmethod
    def get_all_locations(self, page: int) -> list[Location]:
        pass

    @abstractmethod
    def get_location_by_id(self, location_id: int) -> Location:
        pass

    @abstractmethod
    def get_locations_by_warehouse(self, warehouse_id: int) -> list[Location]:
        pass

    @abstractmethod
    def create_location(self, location_request: LocationRequest) -> Location:
        pass

    @abstractmethod
    def update_location(self, location_id: int, location_request: LocationRequest) -> Location:
        pass

    @abstractmethod
    def delete_location(self, location_id: int) -> bool:
        pass
