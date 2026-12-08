from abc import ABC, abstractmethod

from entity.location import Location
from repository.interface.base_repository_interface import BaseRepositoryInterface


class LocationRepositoryInterface(BaseRepositoryInterface[Location], ABC):

    @abstractmethod
    def get_all_by_warehouse(self, warehouse_id: int) -> list[Location]:
        pass
