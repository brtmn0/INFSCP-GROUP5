from datetime import datetime
from typing import List

import pytest
from sqlalchemy.exc import IntegrityError

from entity.item_type import ItemType
from repository.item_type_repository import ItemTypeRepository


def make_item_type(name: str, description: str) -> ItemType:
    return ItemType(
        name=name,
        description=description,
        created_at=datetime(2026, 1, 1, 12, 0, 0),
    )


@pytest.fixture
def repository(db_session):
    yield ItemTypeRepository(db_session.get_bind(), ItemType)

    db_session.rollback()
    db_session.query(ItemType).delete()
    db_session.commit()


class TestItemTypeRepository:

    @pytest.fixture()
    def seed(self, db_session, repository) -> List[ItemType]:
        item_types = [
            make_item_type("Single", "First item type"),
            make_item_type("Multipack", "Second item type"),
        ]
        db_session.add_all(item_types)
        db_session.commit()

        return item_types

    def test_get_all_returns_every_item_type(self, repository, seed):
        item_types = repository.get_all()

        assert sorted(item_type.name for item_type in item_types) == ["Multipack", "Single"]

    def test_get_all_returns_empty_list_when_there_are_no_item_types(self, repository):
        item_types = repository.get_all()

        assert len(item_types) == 0

    def test_create_returns_new_item_type_with_valid_entity(self, repository):
        item_type: ItemType = make_item_type("Single", "New item type")

        new_item_type = repository.create(item_type)

        assert new_item_type is not None
        assert new_item_type.id is not None
        assert new_item_type.name == "Single"

    def test_create_throws_exception_with_invalid_entity(self, repository):
        item_type: ItemType = ItemType()

        with pytest.raises(IntegrityError):
            repository.create(item_type)

    def test_update_returns_updated_item_type_with_valid_entity(self, repository, seed):
        created = repository.create(make_item_type("Old name", "Item type"))

        changed = make_item_type("New name", "Item type")
        changed.id = created.id

        updated_item_type = repository.update(changed)

        assert updated_item_type is not None

        assert updated_item_type.id == created.id
        assert updated_item_type.name == "New name"
        assert updated_item_type.updated_at is not None
        assert repository.get_by_id(created.id).name == "New name"

    def test_update_returns_none_when_item_type_does_not_exist(self, repository):
        unknown = make_item_type("Single", "THIS DOES NOT EXISTS")
        unknown.id = 9999

        assert repository.update(unknown) is None

    def test_update_throws_exception_with_invalid_entity(self, repository):
        created = repository.create(make_item_type("Old name", "Item type"))

        changed = make_item_type("Old name", "Item type")
        changed.id = created.id
        changed.name = None

        with pytest.raises(IntegrityError):
            repository.update(changed)

    def test_get_by_id_returns_the_matching_item_type(self, repository, seed):
        first_item_type = seed[0]

        item_type = repository.get_by_id(first_item_type.id)

        assert item_type is not None
        assert item_type.id is not None
        assert item_type.id == first_item_type.id
        assert item_type.name == "Single"

    def test_get_by_id_returns_none_when_id_does_not_exist(self, repository):
        item_type = repository.get_by_id(999)

        assert item_type is None

    def test_delete_returns_true_when_item_type_deleted(self, repository, seed):
        item_type = seed[0]

        status = repository.delete(item_type.id)

        assert status is True
        assert repository.get_by_id(item_type.id) is None

    def test_delete_returns_none_when_item_type_does_not_exist(self, repository, seed):
        status = repository.delete(32432)

        assert status is None
