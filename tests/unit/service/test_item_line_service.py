from unittest.mock import Mock

import pytest

from dto.item.item_line_request import ItemLineRequest
from entity.item_line import ItemLine
from exceptions.item_line_not_found_error import ItemLineNotFoundError
from repository.interface.item_line_repository_interface import ItemLineRepositoryInterface
from service.item_line_service import ItemLineService


def make_request() -> ItemLineRequest:
    return ItemLineRequest(
        name="Zuivel",
        description="Jumbo assortment line: Zuivel",
    )


@pytest.fixture
def repository():
    return Mock(spec=ItemLineRepositoryInterface)


@pytest.fixture
def service(repository):
    return ItemLineService(repository)


class TestItemLineService:

    def test_get_all_item_lines_returns_the_item_lines_from_the_repository(self, service, repository):
        item_lines = [ItemLine(id=1, name="Zuivel"), ItemLine(id=2, name="Brood")]
        repository.get_all.return_value = item_lines

        assert service.get_all_item_lines(1) == item_lines

    def test_get_all_item_lines_asks_the_repository_for_the_requested_page(self, service, repository):
        repository.get_all.return_value = []

        service.get_all_item_lines(3)

        # page 3 with 20 per page starts after the first 40
        repository.get_all.assert_called_once_with(40, 20)

    def test_get_item_line_by_id_returns_the_item_line_from_the_repository(self, service, repository):
        item_line = ItemLine(id=1, name="Zuivel")
        repository.get_by_id.return_value = item_line

        assert service.get_item_line_by_id(1) is item_line

    def test_get_item_line_by_id_raises_not_found_when_item_line_does_not_exist(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemLineNotFoundError):
            service.get_item_line_by_id(1)

    def test_create_item_line_returns_the_item_line_from_the_repository(self, service, repository):
        created = ItemLine(id=1, name="Zuivel")
        repository.create.return_value = created

        assert service.create_item_line(make_request()) is created

    def test_create_item_line_saves_an_item_line_with_the_request_fields(self, service, repository):
        repository.create.return_value = ItemLine(id=1)

        service.create_item_line(make_request())

        saved = repository.create.call_args.args[0]
        assert saved.name == "Zuivel"
        assert saved.description == "Jumbo assortment line: Zuivel"

    def test_create_item_line_sets_created_at(self, service, repository):
        repository.create.return_value = ItemLine(id=1)

        service.create_item_line(make_request())

        saved = repository.create.call_args.args[0]
        assert saved.created_at is not None

    def test_update_item_line_applies_the_request_fields(self, service, repository):
        existing = ItemLine(id=1, name="Old name", description="Old description")
        repository.get_by_id.return_value = existing
        repository.update.return_value = existing

        updated = service.update_item_line(1, make_request())

        assert updated.name == "Zuivel"
        assert updated.description == "Jumbo assortment line: Zuivel"

    def test_update_item_line_raises_not_found_when_item_line_does_not_exist(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemLineNotFoundError):
            service.update_item_line(1, make_request())

        repository.update.assert_not_called()

    def test_delete_item_line_returns_true_when_item_line_is_deleted(self, service, repository):
        repository.delete.return_value = True

        assert service.delete_item_line(1) is True

    def test_delete_item_line_raises_not_found_when_item_line_does_not_exist(self, service, repository):
        repository.delete.return_value = None

        with pytest.raises(ItemLineNotFoundError):
            service.delete_item_line(1)
