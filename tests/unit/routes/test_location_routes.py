from datetime import datetime
from unittest.mock import Mock

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from entity.location import Location
from exceptions.exception_handlers import register_exception_handlers
from exceptions.location_not_found_error import LocationNotFoundError
from routes.location_routes import LocationRoutes
from service.interface.location_service_interface import LocationServiceInterface


UNKNOWN_ID = 9999


@pytest.fixture
def service():
    return Mock(spec=LocationServiceInterface)


@pytest.fixture
def client(service):
    app = FastAPI()
    register_exception_handlers(app)
    app.include_router(LocationRoutes(service).map_routes())
    return TestClient(app)


def make_location(location_id: int = 1) -> Location:
    return Location(
        id=location_id,
        warehouse_id=1,
        code="LOC-001",
        name="Aisle 1",
        created_at=datetime(2026, 1, 1),
    )


def make_body() -> dict:
    return {
        "location": {
            "warehouse_id": 1,
            "code": "LOC-001",
            "name": "Aisle 1",
        }
    }


class TestLocationRoutes:

    def test_get_all_locations_returns_paged_locations(self, client, service):
        service.get_all_locations.return_value = [make_location()]

        response = client.get("/locations/?page=1")

        assert response.status_code == 200
        assert response.json() == [
            {"id": 1, "warehouse_id": 1, "code": "LOC-001", "name": "Aisle 1"}
        ]
        service.get_all_locations.assert_called_once_with(1)

    def test_get_location_by_id_returns_404_for_missing_location(self, client, service):
        service.get_location_by_id.side_effect = LocationNotFoundError(UNKNOWN_ID)

        response = client.get(f"/locations/{UNKNOWN_ID}")

        assert response.status_code == 404
        assert response.json() == {"detail": f"Location with id {UNKNOWN_ID} was not found"}

    def test_get_location_by_id_rejects_non_positive_id(self, client):
        assert client.get("/locations/0").status_code == 422

    def test_get_locations_by_warehouse_returns_locations(self, client, service):
        service.get_locations_by_warehouse.return_value = [make_location()]

        response = client.get("/warehouses/1/locations")

        assert response.status_code == 200
        assert response.json()[0]["warehouse_id"] == 1

    def test_create_location_returns_201_and_validates_body(self, client, service):
        service.create_location.return_value = make_location()

        response = client.post("/locations/", json=make_body())

        assert response.status_code == 201
        assert response.json()["code"] == "LOC-001"
        invalid_body = {"location": {"warehouse_id": 1}}
        assert client.post("/locations/", json=invalid_body).status_code == 422

    def test_update_location_returns_updated_location(self, client, service):
        service.update_location.return_value = make_location()

        response = client.put("/locations/1", json=make_body())

        assert response.status_code == 200
        service.update_location.assert_called_once()

    def test_delete_location_returns_204(self, client, service):
        service.delete_location.return_value = True

        response = client.delete("/locations/1")

        assert response.status_code == 204
