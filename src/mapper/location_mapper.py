from dto.location.location_response import LocationResponse
from entity.location import Location


class LocationMapper:

    @staticmethod
    def to_dto(location: Location) -> LocationResponse:
        return LocationResponse(
            id=location.id,
            warehouse_id=location.warehouse_id,
            code=location.code,
            name=location.name,
        )
