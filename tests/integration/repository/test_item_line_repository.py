from datetime import datetime
from typing import List

import pytest
from sqlalchemy.exc import IntegrityError

from entity.item_line import ItemLine
from repository.item_line_repository import ItemLineRepository


def make_item_line(name: str, description: str) -> ItemLine:
    return ItemLine(
        name=name,
        description=description,
        created_at=datetime(2026, 1, 1, 12, 0, 0),
    )


@pytest.fixture
def repository(db_session):
    yield ItemLineRepository(db_session.get_bind(), ItemLine)

    db_session.rollback()
    db_session.query(ItemLine).delete()
    db_session.commit()


class TestItemLineRepository:

    @pytest.fixture()
    def seed(self, db_session, repository) -> List[ItemLine]:
        item_lines = [
            make_item_line("Zuivel", "First item line"),
            make_item_line("Brood", "Second item line"),
        ]
        db_session.add_all(item_lines)
        db_session.commit()

        return item_lines

    def test_get_all_returns_every_item_line(self, repository, seed):
        item_lines = repository.get_all()

        assert sorted(item_line.name for item_line in item_lines) == ["Brood", "Zuivel"]

    def test_get_all_returns_empty_list_when_there_are_no_item_lines(self, repository):
        item_lines = repository.get_all()

        assert len(item_lines) == 0

    def test_create_returns_new_item_line_with_valid_entity(self, repository):
        item_line: ItemLine = make_item_line("Zuivel", "New item line")

        new_item_line = repository.create(item_line)

        assert new_item_line is not None
        assert new_item_line.id is not None
        assert new_item_line.name == "Zuivel"

    def test_create_throws_exception_with_invalid_entity(self, repository):
        item_line: ItemLine = ItemLine()

        with pytest.raises(IntegrityError):
            repository.create(item_line)

    def test_update_returns_updated_item_line_with_valid_entity(self, repository, seed):
        created = repository.create(make_item_line("Old name", "Item line"))

        changed = make_item_line("New name", "Item line")
        changed.id = created.id

        updated_item_line = repository.update(changed)

        assert updated_item_line is not None

        assert updated_item_line.id == created.id
        assert updated_item_line.name == "New name"
        assert updated_item_line.updated_at is not None
        assert repository.get_by_id(created.id).name == "New name"

    def test_update_returns_none_when_item_line_does_not_exist(self, repository):
        unknown = make_item_line("Zuivel", "THIS DOES NOT EXISTS")
        unknown.id = 9999

        assert repository.update(unknown) is None

    def test_update_throws_exception_with_invalid_entity(self, repository):
        created = repository.create(make_item_line("Old name", "Item line"))

        changed = make_item_line("Old name", "Item line")
        changed.id = created.id
        changed.name = None

        with pytest.raises(IntegrityError):
            repository.update(changed)

    def test_get_by_id_returns_the_matching_item_line(self, repository, seed):
        first_item_line = seed[0]

        item_line = repository.get_by_id(first_item_line.id)

        assert item_line is not None
        assert item_line.id is not None
        assert item_line.id == first_item_line.id
        assert item_line.name == "Zuivel"

    def test_get_by_id_returns_none_when_id_does_not_exist(self, repository):
        item_line = repository.get_by_id(999)

        assert item_line is None

    def test_delete_returns_true_when_item_line_deleted(self, repository, seed):
        item_line = seed[0]

        status = repository.delete(item_line.id)

        assert status is True
        assert repository.get_by_id(item_line.id) is None

    def test_delete_returns_none_when_item_line_does_not_exist(self, repository, seed):
        status = repository.delete(32432)

        assert status is None
