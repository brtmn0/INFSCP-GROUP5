from exceptions.not_found_error import NotFoundError


class LocationNotFoundError(NotFoundError):
    def __init__(self, location_id: int):
        super().__init__("Location", location_id)
