from unittest.mock import Mock

import pytest

from dto.item.item_type_request import ItemTypeRequest
from entity.item_type import ItemType
from exceptions.item_type_not_found_error import ItemTypeNotFoundError
from repository.interface.item_type_repository_interface import ItemTypeRepositoryInterface
from service.item_type_service import ItemTypeService


def make_request() -> ItemTypeRequest:
    return ItemTypeRequest(
        name="Multipack",
        description="Packaging tier: Multipack",
    )


@pytest.fixture
def repository():
    return Mock(spec=ItemTypeRepositoryInterface)


@pytest.fixture
def service(repository):
    return ItemTypeService(repository)


class TestItemTypeService:

    def test_get_all_item_types_returns_the_item_types_from_the_repository(self, service, repository):
        item_types = [ItemType(id=1, name="Single"), ItemType(id=2, name="Multipack")]
        repository.get_all.return_value = item_types

        assert service.get_all_item_types(1) == item_types

    def test_get_all_item_types_asks_the_repository_for_the_requested_page(self, service, repository):
        repository.get_all.return_value = []

        service.get_all_item_types(3)

        # page 3 with 20 per page starts after the first 40
        repository.get_all.assert_called_once_with(40, 20)

    def test_get_item_type_by_id_returns_the_item_type_from_the_repository(self, service, repository):
        item_type = ItemType(id=1, name="Single")
        repository.get_by_id.return_value = item_type

        assert service.get_item_type_by_id(1) is item_type

    def test_get_item_type_by_id_raises_not_found_when_item_type_does_not_exist(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemTypeNotFoundError):
            service.get_item_type_by_id(1)

    def test_create_item_type_returns_the_item_type_from_the_repository(self, service, repository):
        created = ItemType(id=1, name="Multipack")
        repository.create.return_value = created

        assert service.create_item_type(make_request()) is created

    def test_create_item_type_saves_an_item_type_with_the_request_fields(self, service, repository):
        repository.create.return_value = ItemType(id=1)

        service.create_item_type(make_request())

        saved = repository.create.call_args.args[0]
        assert saved.name == "Multipack"
        assert saved.description == "Packaging tier: Multipack"

    def test_create_item_type_sets_created_at(self, service, repository):
        repository.create.return_value = ItemType(id=1)

        service.create_item_type(make_request())

        saved = repository.create.call_args.args[0]
        assert saved.created_at is not None

    def test_update_item_type_applies_the_request_fields(self, service, repository):
        existing = ItemType(id=1, name="Old name", description="Old description")
        repository.get_by_id.return_value = existing
        repository.update.return_value = existing

        updated = service.update_item_type(1, make_request())

        assert updated.name == "Multipack"
        assert updated.description == "Packaging tier: Multipack"

    def test_update_item_type_raises_not_found_when_item_type_does_not_exist(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemTypeNotFoundError):
            service.update_item_type(1, make_request())

        repository.update.assert_not_called()

    def test_delete_item_type_returns_true_when_item_type_is_deleted(self, service, repository):
        repository.delete.return_value = True

        assert service.delete_item_type(1) is True

    def test_delete_item_type_raises_not_found_when_item_type_does_not_exist(self, service, repository):
        repository.delete.return_value = None

        with pytest.raises(ItemTypeNotFoundError):
            service.delete_item_type(1)
