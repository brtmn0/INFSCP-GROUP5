from datetime import datetime
from unittest.mock import Mock

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from entity.transfer import Transfer
from exceptions.exception_handlers import register_exception_handlers
from exceptions.transfer_not_found_error import TransferNotFoundError
from routes.transfer_routes import TransferRoutes
from service.interface.transfer_service_interface import TransferServiceInterface


UNKNOWN_ID = 9999


@pytest.fixture
def service():
    return Mock(spec=TransferServiceInterface)


@pytest.fixture
def client(service):
    app = FastAPI()
    register_exception_handlers(app)
    app.include_router(TransferRoutes(service).map_routes())
    return TestClient(app)


def make_transfer(transfer_id: int = 1) -> Transfer:
    return Transfer(
        id=transfer_id,
        from_location_id=369,
        to_location_id=320,
        transfer_status="Scheduled",
        created_at=datetime(2026, 1, 1),
    )


def make_body() -> dict:
    return {"transfer": {"from_location_id": 369, "to_location_id": 320}}


class TestTransferRoutes:

    def test_get_all_transfers_returns_paged_transfers(self, client, service):
        service.get_all_transfers.return_value = [make_transfer()]

        response = client.get("/transfers/?page=1")

        assert response.status_code == 200
        assert response.json()[0]["id"] == 1
        assert response.json()[0]["from_location_id"] == 369
        service.get_all_transfers.assert_called_once_with(1)

    def test_get_transfer_by_id_returns_404_for_missing_transfer(self, client, service):
        service.get_transfer_by_id.side_effect = TransferNotFoundError(UNKNOWN_ID)

        response = client.get(f"/transfers/{UNKNOWN_ID}")

        assert response.status_code == 404
        assert response.json() == {"detail": f"Transfer with id {UNKNOWN_ID} was not found"}

    def test_get_transfer_by_id_rejects_non_positive_id(self, client):
        assert client.get("/transfers/0").status_code == 422

    def test_create_transfer_returns_201_and_validates_body(self, client, service):
        service.create_transfer.return_value = make_transfer()

        response = client.post("/transfers/", json=make_body())

        assert response.status_code == 201
        assert response.json()["transfer_status"] == "Scheduled"
        invalid_body = {"transfer": {"from_location_id": 369}}
        assert client.post("/transfers/", json=invalid_body).status_code == 422

    def test_update_transfer_returns_updated_transfer(self, client, service):
        service.update_transfer.return_value = make_transfer()

        response = client.put("/transfers/1", json=make_body())

        assert response.status_code == 200
        service.update_transfer.assert_called_once()

    def test_delete_transfer_returns_204(self, client, service):
        service.delete_transfer.return_value = True

        response = client.delete("/transfers/1")

        assert response.status_code == 204
