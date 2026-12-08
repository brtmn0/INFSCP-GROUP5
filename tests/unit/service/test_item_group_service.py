from unittest.mock import Mock

import pytest

from dto.item.item_group_request import ItemGroupRequest
from entity.item_group import ItemGroup
from exceptions.item_group_not_found_error import ItemGroupNotFoundError
from repository.interface.item_group_repository_interface import ItemGroupRepositoryInterface
from service.item_group_service import ItemGroupService


def make_request() -> ItemGroupRequest:
    return ItemGroupRequest(
        name="Diepvries",
        description="Temperature/handling regime: Diepvries",
    )


@pytest.fixture
def repository():
    return Mock(spec=ItemGroupRepositoryInterface)


@pytest.fixture
def service(repository):
    return ItemGroupService(repository)


class TestItemGroupService:

    def test_get_all_item_groups_returns_the_item_groups_from_the_repository(self, service, repository):
        item_groups = [ItemGroup(id=1, name="Vers"), ItemGroup(id=2, name="Diepvries")]
        repository.get_all.return_value = item_groups

        assert service.get_all_item_groups(1) == item_groups

    def test_get_all_item_groups_asks_the_repository_for_the_requested_page(self, service, repository):
        repository.get_all.return_value = []

        service.get_all_item_groups(3)

        # page 3 with 20 per page starts after the first 40
        repository.get_all.assert_called_once_with(40, 20)

    def test_get_item_group_by_id_returns_the_item_group_from_the_repository(self, service, repository):
        item_group = ItemGroup(id=1, name="Vers")
        repository.get_by_id.return_value = item_group

        assert service.get_item_group_by_id(1) is item_group

    def test_get_item_group_by_id_raises_not_found_when_item_group_does_not_exist(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemGroupNotFoundError):
            service.get_item_group_by_id(1)

    def test_create_item_group_returns_the_item_group_from_the_repository(self, service, repository):
        created = ItemGroup(id=1, name="Diepvries")
        repository.create.return_value = created

        assert service.create_item_group(make_request()) is created

    def test_create_item_group_saves_an_item_group_with_the_request_fields(self, service, repository):
        repository.create.return_value = ItemGroup(id=1)

        service.create_item_group(make_request())

        saved = repository.create.call_args.args[0]
        assert saved.name == "Diepvries"
        assert saved.description == "Temperature/handling regime: Diepvries"

    def test_create_item_group_sets_created_at(self, service, repository):
        repository.create.return_value = ItemGroup(id=1)

        service.create_item_group(make_request())

        saved = repository.create.call_args.args[0]
        assert saved.created_at is not None

    def test_update_item_group_applies_the_request_fields(self, service, repository):
        existing = ItemGroup(id=1, name="Old name", description="Old description")
        repository.get_by_id.return_value = existing
        repository.update.return_value = existing

        updated = service.update_item_group(1, make_request())

        assert updated.name == "Diepvries"
        assert updated.description == "Temperature/handling regime: Diepvries"

    def test_update_item_group_raises_not_found_when_item_group_does_not_exist(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemGroupNotFoundError):
            service.update_item_group(1, make_request())

        repository.update.assert_not_called()

    def test_delete_item_group_returns_true_when_item_group_is_deleted(self, service, repository):
        repository.delete.return_value = True

        assert service.delete_item_group(1) is True

    def test_delete_item_group_raises_not_found_when_item_group_does_not_exist(self, service, repository):
        repository.delete.return_value = None

        with pytest.raises(ItemGroupNotFoundError):
            service.delete_item_group(1)
