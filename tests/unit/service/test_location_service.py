from unittest.mock import Mock

import pytest

from dto.location.location_request import LocationRequest
from entity.location import Location
from exceptions.location_not_found_error import LocationNotFoundError
from repository.interface.location_repository_interface import LocationRepositoryInterface
from service.interface.warehouse_service_interface import WarehouseServiceInterface
from service.location_service import LocationService


@pytest.fixture
def location_repository():
    return Mock(spec=LocationRepositoryInterface)


@pytest.fixture
def warehouse_service():
    return Mock(spec=WarehouseServiceInterface)


@pytest.fixture
def service(location_repository, warehouse_service):
    return LocationService(location_repository, warehouse_service)


def make_request() -> LocationRequest:
    return LocationRequest(warehouse_id=1, code="LOC-001", name="Aisle 1")


class TestLocationService:

    def test_get_all_locations_uses_requested_page(self, service, location_repository):
        expected = [Location(id=1, warehouse_id=1, code="LOC-001", name="Aisle 1")]
        location_repository.get_all.return_value = expected

        assert service.get_all_locations(2) == expected
        location_repository.get_all.assert_called_once_with(20, 20)

    def test_get_location_by_id_returns_location(self, service, location_repository):
        expected = Location(id=1, warehouse_id=1, code="LOC-001", name="Aisle 1")
        location_repository.get_by_id.return_value = expected

        assert service.get_location_by_id(1) is expected

    def test_get_location_by_id_raises_when_location_is_missing(self, service, location_repository):
        location_repository.get_by_id.return_value = None

        with pytest.raises(LocationNotFoundError):
            service.get_location_by_id(42)

    def test_get_locations_by_warehouse_checks_warehouse_exists(
        self, service, location_repository, warehouse_service
    ):
        expected = [Location(id=1, warehouse_id=1, code="LOC-001", name="Aisle 1")]
        location_repository.get_all_by_warehouse.return_value = expected

        assert service.get_locations_by_warehouse(1) == expected
        warehouse_service.get_warehouse_by_id.assert_called_once_with(1)

    def test_create_location_checks_warehouse_and_saves_request_fields(
        self, service, location_repository, warehouse_service
    ):
        created = Location(id=1, warehouse_id=1, code="LOC-001", name="Aisle 1")
        location_repository.create.return_value = created

        assert service.create_location(make_request()) is created
        warehouse_service.get_warehouse_by_id.assert_called_once_with(1)
        saved = location_repository.create.call_args.args[0]
        assert saved.warehouse_id == 1
        assert saved.code == "LOC-001"
        assert saved.name == "Aisle 1"
        assert saved.created_at is not None

    def test_update_location_raises_when_location_is_missing(self, service, location_repository):
        location_repository.get_by_id.return_value = None

        with pytest.raises(LocationNotFoundError):
            service.update_location(42, make_request())

        location_repository.update.assert_not_called()

    def test_update_location_applies_request_fields(
        self, service, location_repository, warehouse_service
    ):
        existing = Location(
            id=1,
            warehouse_id=1,
            code="LOC-OLD",
            name="Old name",
        )
        location_repository.get_by_id.return_value = existing
        location_repository.update.return_value = existing

        updated = service.update_location(1, make_request())

        assert updated.code == "LOC-001"
        assert updated.name == "Aisle 1"
        warehouse_service.get_warehouse_by_id.assert_called_once_with(1)

    def test_delete_location_returns_true(self, service, location_repository):
        location_repository.delete.return_value = True

        assert service.delete_location(1) is True

    def test_delete_location_raises_when_location_is_missing(self, service, location_repository):
        location_repository.delete.return_value = None

        with pytest.raises(LocationNotFoundError):
            service.delete_location(42)
