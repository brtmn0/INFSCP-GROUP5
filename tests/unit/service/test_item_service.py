from unittest.mock import Mock

import pytest

from dto.item.item_request import ItemRequest
from entity.item import Item
from entity.item_group import ItemGroup
from entity.item_line import ItemLine
from entity.item_type import ItemType
from exceptions.item_line_not_found_error import ItemLineNotFoundError
from exceptions.item_not_found_error import ItemNotFoundError
from exceptions.item_type_not_found_error import ItemTypeNotFoundError
from repository.interface.item_repository_interface import ItemRepositoryInterface
from service.interface.item_group_service_interface import ItemGroupServiceInterface
from service.interface.item_line_service_interface import ItemLineServiceInterface
from service.interface.item_type_service_interface import ItemTypeServiceInterface
from service.item_service import ItemService


def make_request() -> ItemRequest:
    return ItemRequest(
        code="ITM-000001",
        description="Jumbo Summer Sprinkles IJsjes 6 Stuks",
        barcode="4313291212776",
        model_number="VS-10414",
        commodity_code=6268604,
        unit_weight=0.336,
        item_line_id=5,
        item_group_id=3,
        item_type_id=2,
        min_purchase_qty=24,
        case_size=6,
        packaging_type="Case",
        order_multiple=1,
        supplier_sku="SKU-9642297",
    )


@pytest.fixture
def repository():
    return Mock(spec=ItemRepositoryInterface)


@pytest.fixture
def item_line_service():
    return Mock(spec=ItemLineServiceInterface)


@pytest.fixture
def item_group_service():
    return Mock(spec=ItemGroupServiceInterface)


@pytest.fixture
def item_type_service():
    return Mock(spec=ItemTypeServiceInterface)


@pytest.fixture
def service(repository, item_line_service, item_group_service, item_type_service):
    return ItemService(repository, item_line_service, item_group_service, item_type_service)


class TestItemService:

    def test_get_all_items_returns_the_items_from_the_repository(self, service, repository):
        items = [Item(id=1, code="ITM-ONE"), Item(id=2, code="ITM-TWO")]
        repository.get_all.return_value = items

        assert service.get_all_items(1) == items

    def test_get_all_items_asks_the_repository_for_the_requested_page(self, service, repository):
        repository.get_all.return_value = []

        service.get_all_items(3)

        # page 3 with 20 per page starts after the first 40
        repository.get_all.assert_called_once_with(40, 20)

    def test_get_item_by_id_returns_the_item_from_the_repository(self, service, repository):
        item = Item(id=1, code="ITM-ONE")
        repository.get_by_id.return_value = item

        assert service.get_item_by_id(1) is item

    def test_get_item_by_id_raises_not_found_when_item_does_not_exist(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemNotFoundError):
            service.get_item_by_id(1)

    def test_get_item_line_returns_the_item_line_of_the_item(self, service, repository, item_line_service):
        item_line = ItemLine(id=5, name="Diepvries")
        repository.get_by_id.return_value = Item(id=1, item_line_id=5)
        item_line_service.get_item_line_by_id.return_value = item_line

        assert service.get_item_line(1) is item_line
        item_line_service.get_item_line_by_id.assert_called_once_with(5)

    def test_get_item_line_raises_not_found_when_item_does_not_exist(self, service, repository, item_line_service):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemNotFoundError):
            service.get_item_line(1)

        item_line_service.get_item_line_by_id.assert_not_called()

    def test_get_item_group_returns_the_item_group_of_the_item(self, service, repository, item_group_service):
        item_group = ItemGroup(id=3, name="Diepvries")
        repository.get_by_id.return_value = Item(id=1, item_group_id=3)
        item_group_service.get_item_group_by_id.return_value = item_group

        assert service.get_item_group(1) is item_group
        item_group_service.get_item_group_by_id.assert_called_once_with(3)

    def test_get_item_group_raises_not_found_when_item_does_not_exist(self, service, repository, item_group_service):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemNotFoundError):
            service.get_item_group(1)

        item_group_service.get_item_group_by_id.assert_not_called()

    def test_get_item_type_returns_the_item_type_of_the_item(self, service, repository, item_type_service):
        item_type = ItemType(id=2, name="Multipack")
        repository.get_by_id.return_value = Item(id=1, item_type_id=2)
        item_type_service.get_item_type_by_id.return_value = item_type

        assert service.get_item_type(1) is item_type
        item_type_service.get_item_type_by_id.assert_called_once_with(2)

    def test_get_item_type_raises_not_found_when_item_does_not_exist(self, service, repository, item_type_service):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemNotFoundError):
            service.get_item_type(1)

        item_type_service.get_item_type_by_id.assert_not_called()

    def test_create_item_returns_the_item_from_the_repository(self, service, repository):
        created = Item(id=1, code="ITM-000001")
        repository.create.return_value = created

        assert service.create_item(make_request()) is created

    def test_create_item_saves_an_item_with_the_request_fields(self, service, repository):
        repository.create.return_value = Item(id=1)

        service.create_item(make_request())

        saved = repository.create.call_args.args[0]
        assert saved.code == "ITM-000001"
        assert saved.description == "Jumbo Summer Sprinkles IJsjes 6 Stuks"
        assert saved.item_line_id == 5
        assert saved.created_at is not None

    def test_create_item_raises_not_found_when_item_line_does_not_exist(self, service, repository, item_line_service):
        item_line_service.get_item_line_by_id.side_effect = ItemLineNotFoundError(5)

        with pytest.raises(ItemLineNotFoundError):
            service.create_item(make_request())

        repository.create.assert_not_called()

    def test_update_item_applies_the_request_fields(self, service, repository):
        existing = Item(id=1, code="OLD", description="Old description")
        repository.get_by_id.return_value = existing
        repository.update.return_value = existing

        updated = service.update_item(1, make_request())

        assert updated.code == "ITM-000001"
        assert updated.description == "Jumbo Summer Sprinkles IJsjes 6 Stuks"

    def test_update_item_raises_not_found_when_item_does_not_exist(self, service, repository):
        repository.get_by_id.return_value = None

        with pytest.raises(ItemNotFoundError):
            service.update_item(1, make_request())

        repository.update.assert_not_called()

    def test_update_item_raises_not_found_when_item_type_does_not_exist(self, service, repository, item_type_service):
        repository.get_by_id.return_value = Item(id=1, code="OLD")
        item_type_service.get_item_type_by_id.side_effect = ItemTypeNotFoundError(2)

        with pytest.raises(ItemTypeNotFoundError):
            service.update_item(1, make_request())

        repository.update.assert_not_called()

    def test_delete_item_returns_true_when_item_is_deleted(self, service, repository):
        repository.delete.return_value = True

        assert service.delete_item(1) is True

    def test_delete_item_raises_not_found_when_item_does_not_exist(self, service, repository):
        repository.delete.return_value = None

        with pytest.raises(ItemNotFoundError):
            service.delete_item(1)
