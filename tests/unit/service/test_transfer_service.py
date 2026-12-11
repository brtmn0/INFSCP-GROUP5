from datetime import datetime
from unittest.mock import Mock

import pytest

from dto.transfer.transfer_request import TransferRequest
from entity.transfer import Transfer
from exceptions.location_not_found_error import LocationNotFoundError
from exceptions.transfer_not_found_error import TransferNotFoundError
from repository.interface.transfer_repository_interface import TransferRepositoryInterface
from service.interface.location_service_interface import LocationServiceInterface
from service.transfer_service import TransferService


@pytest.fixture
def repository():
    return Mock(spec=TransferRepositoryInterface)


@pytest.fixture
def location_service():
    return Mock(spec=LocationServiceInterface)


@pytest.fixture
def service(repository, location_service):
    return TransferService(repository, location_service)


def make_request() -> TransferRequest:
    return TransferRequest(from_location_id=1, to_location_id=2)


class TestTransferService:

    def test_get_all_transfers_uses_page_offset(self, service, repository):
        transfers = [Transfer(id=1)]
        repository.get_all.return_value = transfers

        assert service.get_all_transfers(2) == transfers
        repository.get_all.assert_called_once_with(20, 20)

    def test_get_transfer_by_id_raises_when_transfer_is_missing(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(TransferNotFoundError):
            service.get_transfer_by_id(1)

    def test_create_transfer_sets_scheduled_status_and_validates_locations(
        self,
        service,
        repository,
        location_service,
    ):
        repository.create.side_effect = lambda transfer: transfer

        result = service.create_transfer(make_request())

        saved = repository.create.call_args.args[0]
        assert result is saved
        assert saved.transfer_status == "Scheduled"
        assert saved.created_at is not None
        assert saved.from_location_id == 1
        assert saved.to_location_id == 2
        assert location_service.get_location_by_id.call_count == 2

    def test_create_transfer_does_not_save_when_a_location_is_missing(
        self,
        service,
        repository,
        location_service,
    ):
        location_service.get_location_by_id.side_effect = LocationNotFoundError(2)

        with pytest.raises(LocationNotFoundError):
            service.create_transfer(make_request())

        repository.create.assert_not_called()

    def test_update_transfer_changes_locations_and_preserves_status(
        self,
        service,
        repository,
    ):
        existing = Transfer(
            id=1,
            from_location_id=3,
            to_location_id=4,
            transfer_status="Processed",
            created_at=datetime.now(),
        )
        repository.get_by_id.return_value = existing
        repository.update.return_value = existing

        updated = service.update_transfer(1, make_request())

        assert updated.from_location_id == 1
        assert updated.to_location_id == 2
        assert updated.transfer_status == "Processed"

    def test_delete_transfer_raises_when_transfer_is_missing(self, service, repository):
        repository.delete.return_value = None

        with pytest.raises(TransferNotFoundError):
            service.delete_transfer(1)
