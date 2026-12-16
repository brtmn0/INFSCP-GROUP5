import json
import logging
from datetime import datetime
from pathlib import Path

from sqlalchemy import Connection, Engine, func, select, text
from sqlalchemy.orm import Session

from entity.base import Base
from entity.inventory import Inventory
from entity.location import Location
from entity.item import Item
from entity.item_group import ItemGroup
from entity.item_line import ItemLine
from entity.item_type import ItemType
from entity.warehouse import Warehouse

logger = logging.getLogger(__name__)


class DatabaseSeeder:

    def __init__(self, engine: Engine | Connection, data_folder: Path):
        self.__engine = engine
        self.__data_folder = data_folder

    def seed(self) -> None:
        """
            Seed the database with the fixture's data.
        """
        Base.metadata.create_all(self.__engine)

        # Define here what tables to be seeded, so add your table/entity here whenever you want to seed it!!
        # Otherwise it wont do anything.
        self.__seed_table(Warehouse, "warehouse.json")
        self.__seed_table(ItemType, "item_type.json")
        self.__seed_table(ItemGroup, "item_group.json")
        self.__seed_table(ItemLine, "item_line.json")
        self.__seed_table(Item, "item.json")
        self.__seed_table(Location, "location.json")
        self.__seed_table(Inventory, "inventory.json")

    def __seed_table(self, entity: type[Base], file_name: str) -> None:
        table_name = entity.__tablename__

        with Session(self.__engine) as session:

            # Check if the table is already seeded/has data.
            row_count = session.scalar(select(func.count()).select_from(entity))
            if row_count > 0:
                logger.debug("Skipped seeding %s, it already has %d rows", table_name, row_count)
                return

            rows = json.loads((self.__data_folder / file_name).read_text(encoding="utf-8"))
            for row in rows:
                session.add(self.__to_entity(entity, row))

            # Inventory has no fixture IDs. PostgreSQL advances its sequence on insert.
            if rows and "id" in rows[0]:
                highest_id = max(row["id"] for row in rows)
                session.execute(text(f"SELECT setval('{table_name}_id_seq', {highest_id})"))

            session.commit()
            logger.info("Seeded %s with %d rows", table_name, len(rows))


    @staticmethod
    def __to_entity(entity: type[Base], row: dict) -> Base:
        """
            Map the fixture JSON data to the passed entity.

            Parameters:
                entity (type[Base]): Entity to map
                row (dict): Fixture JSON data

            Returns:
                Base: Entity instance
        """

        # Use only the fields of the entity, so if the JSON fixture contains other fields that
        # the entity does not has it drop those fields because the entity is leading
        columns = entity.__table__.columns.keys()
        values = {key: value for key, value in row.items() if key in columns}

        # parse the string created_at in the json to datetime type
        values["created_at"] = datetime.fromisoformat(values["created_at"])
        if values.get("updated_at") is not None:
            values["updated_at"] = datetime.fromisoformat(values["updated_at"])

        return entity(**values)
