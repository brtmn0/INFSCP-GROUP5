from sqlalchemy import Engine, select
from sqlalchemy.orm import Session

from entity.location import Location
from repository.base_repository import BaseRepository
from repository.interface.location_repository_interface import LocationRepositoryInterface


class LocationRepository(BaseRepository[Location], LocationRepositoryInterface):

    def __init__(self, engine: Engine):
        super().__init__(engine, Location)

    def get_all_by_warehouse(self, warehouse_id: int) -> list[Location]:
        statement = select(Location).where(Location.warehouse_id == warehouse_id)
        with Session(self.engine) as session:
            return list(session.scalars(statement).all())
