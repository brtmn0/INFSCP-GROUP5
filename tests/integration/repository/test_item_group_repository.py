from datetime import datetime
from typing import List

import pytest
from sqlalchemy.exc import IntegrityError

from entity.item_group import ItemGroup
from repository.item_group_repository import ItemGroupRepository


def make_item_group(name: str, description: str) -> ItemGroup:
    return ItemGroup(
        name=name,
        description=description,
        created_at=datetime(2026, 1, 1, 12, 0, 0),
    )


@pytest.fixture
def repository(db_session):
    yield ItemGroupRepository(db_session.get_bind(), ItemGroup)

    db_session.rollback()
    db_session.query(ItemGroup).delete()
    db_session.commit()


class TestItemGroupRepository:

    @pytest.fixture()
    def seed(self, db_session, repository) -> List[ItemGroup]:
        item_groups = [
            make_item_group("Vers", "First item group"),
            make_item_group("Diepvries", "Second item group"),
        ]
        db_session.add_all(item_groups)
        db_session.commit()

        return item_groups

    def test_get_all_returns_every_item_group(self, repository, seed):
        item_groups = repository.get_all()

        assert sorted(item_group.name for item_group in item_groups) == ["Diepvries", "Vers"]

    def test_get_all_returns_empty_list_when_there_are_no_item_groups(self, repository):
        item_groups = repository.get_all()

        assert len(item_groups) == 0

    def test_create_returns_new_item_group_with_valid_entity(self, repository):
        item_group: ItemGroup = make_item_group("Vers", "New item group")

        new_item_group = repository.create(item_group)

        assert new_item_group is not None
        assert new_item_group.id is not None
        assert new_item_group.name == "Vers"

    def test_create_throws_exception_with_invalid_entity(self, repository):
        item_group: ItemGroup = ItemGroup()

        with pytest.raises(IntegrityError):
            repository.create(item_group)

    def test_update_returns_updated_item_group_with_valid_entity(self, repository, seed):
        created = repository.create(make_item_group("Old name", "Item group"))

        changed = make_item_group("New name", "Item group")
        changed.id = created.id

        updated_item_group = repository.update(changed)

        assert updated_item_group is not None

        assert updated_item_group.id == created.id
        assert updated_item_group.name == "New name"
        assert updated_item_group.updated_at is not None
        assert repository.get_by_id(created.id).name == "New name"

    def test_update_returns_none_when_item_group_does_not_exist(self, repository):
        unknown = make_item_group("Vers", "THIS DOES NOT EXISTS")
        unknown.id = 9999

        assert repository.update(unknown) is None

    def test_update_throws_exception_with_invalid_entity(self, repository):
        created = repository.create(make_item_group("Old name", "Item group"))

        changed = make_item_group("Old name", "Item group")
        changed.id = created.id
        changed.name = None

        with pytest.raises(IntegrityError):
            repository.update(changed)

    def test_get_by_id_returns_the_matching_item_group(self, repository, seed):
        first_item_group = seed[0]

        item_group = repository.get_by_id(first_item_group.id)

        assert item_group is not None
        assert item_group.id is not None
        assert item_group.id == first_item_group.id
        assert item_group.name == "Vers"

    def test_get_by_id_returns_none_when_id_does_not_exist(self, repository):
        item_group = repository.get_by_id(999)

        assert item_group is None

    def test_delete_returns_true_when_item_group_deleted(self, repository, seed):
        item_group = seed[0]

        status = repository.delete(item_group.id)

        assert status is True
        assert repository.get_by_id(item_group.id) is None

    def test_delete_returns_none_when_item_group_does_not_exist(self, repository, seed):
        status = repository.delete(32432)

        assert status is None
