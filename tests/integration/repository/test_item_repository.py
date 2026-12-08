from datetime import datetime
from typing import List

import pytest
from sqlalchemy.exc import IntegrityError

from entity.item import Item
from entity.item_group import ItemGroup
from entity.item_line import ItemLine
from entity.item_type import ItemType
from repository.item_repository import ItemRepository

CREATED_AT = datetime(2026, 1, 1, 12, 0, 0)


def make_item(code: str, description: str, references: dict) -> Item:
    return Item(
        code=code,
        description=description,
        barcode="8710400000000",
        model_number="VS-10000",
        commodity_code=1234567,
        unit_weight=0.5,
        min_purchase_qty=24,
        case_size=6,
        packaging_type="Case",
        order_multiple=1,
        supplier_sku="SKU-1000000",
        created_at=CREATED_AT,
        **references,
    )


@pytest.fixture
def repository(db_session):
    yield ItemRepository(db_session.get_bind(), Item)

    # the items go first, because they refer to the other three tables
    db_session.rollback()
    db_session.query(Item).delete()
    db_session.query(ItemLine).delete()
    db_session.query(ItemGroup).delete()
    db_session.query(ItemType).delete()
    db_session.commit()


@pytest.fixture
def references(db_session, repository) -> dict:
    """An item can only be saved when its item line, item group and item type exist."""
    item_line = ItemLine(name="Zuivel", description="Test item line", created_at=CREATED_AT)
    item_group = ItemGroup(name="Vers", description="Test item group", created_at=CREATED_AT)
    item_type = ItemType(name="Single", description="Test item type", created_at=CREATED_AT)
    db_session.add_all([item_line, item_group, item_type])
    db_session.commit()

    return {
        "item_line_id": item_line.id,
        "item_group_id": item_group.id,
        "item_type_id": item_type.id,
    }


class TestItemRepository:

    @pytest.fixture()
    def seed(self, db_session, repository, references) -> List[Item]:
        items = [
            make_item("ITM-ONE", "First item", references),
            make_item("ITM-TWO", "Second item", references),
        ]
        db_session.add_all(items)
        db_session.commit()

        return items

    def test_get_all_returns_every_item(self, repository, seed):
        items = repository.get_all()

        assert sorted(item.code for item in items) == ["ITM-ONE", "ITM-TWO"]

    def test_get_all_returns_empty_list_when_there_are_no_items(self, repository):
        items = repository.get_all()

        assert len(items) == 0

    def test_create_returns_new_item_with_valid_entity(self, repository, references):
        item: Item = make_item("ITM-ONE", "New item", references)

        new_item = repository.create(item)

        assert new_item is not None
        assert new_item.id is not None
        assert new_item.code == "ITM-ONE"
        assert new_item.item_line_id == references["item_line_id"]

    def test_create_throws_exception_with_invalid_entity(self, repository):
        item: Item = Item()

        with pytest.raises(IntegrityError):
            repository.create(item)

    def test_create_throws_exception_when_item_line_does_not_exist(self, repository, references):
        item: Item = make_item("ITM-ONE", "New item", references)
        item.item_line_id = 9999

        with pytest.raises(IntegrityError):
            repository.create(item)

    def test_update_returns_updated_item_with_valid_entity(self, repository, references):
        created = repository.create(make_item("ITM-ONE", "Old description", references))

        changed = make_item("ITM-ONE", "New description", references)
        changed.id = created.id

        updated_item = repository.update(changed)

        assert updated_item is not None

        assert updated_item.id == created.id
        assert updated_item.description == "New description"
        assert updated_item.updated_at is not None
        assert repository.get_by_id(created.id).description == "New description"

    def test_update_returns_none_when_item_does_not_exist(self, repository, references):
        unknown = make_item("ITM-ONE", "THIS DOES NOT EXISTS", references)
        unknown.id = 9999

        assert repository.update(unknown) is None

    def test_update_throws_exception_with_invalid_entity(self, repository, references):
        created = repository.create(make_item("ITM-ONE", "Old description", references))

        changed = make_item("ITM-ONE", "Old description", references)
        changed.id = created.id
        changed.code = None

        with pytest.raises(IntegrityError):
            repository.update(changed)

    def test_get_by_id_returns_the_matching_item(self, repository, seed):
        first_item = seed[0]

        item = repository.get_by_id(first_item.id)

        assert item is not None
        assert item.id is not None
        assert item.id == first_item.id
        assert item.code == "ITM-ONE"

    def test_get_by_id_returns_none_when_id_does_not_exist(self, repository):
        item = repository.get_by_id(999)

        assert item is None

    def test_delete_returns_true_when_item_deleted(self, repository, seed):
        item = seed[0]

        status = repository.delete(item.id)

        assert status is True
        assert repository.get_by_id(item.id) is None

    def test_delete_returns_none_when_item_does_not_exist(self, repository, seed):
        status = repository.delete(32432)

        assert status is None
