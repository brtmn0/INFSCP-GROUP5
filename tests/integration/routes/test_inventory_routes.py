from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from database_seeder import DatabaseSeeder
from entity.inventory import Inventory
from entity.item import Item
from entity.item_group import ItemGroup
from entity.item_line import ItemLine
from entity.item_type import ItemType
from exceptions.exception_handlers import register_exception_handlers
from repository.inventory_repository import InventoryRepository
from repository.item_group_repository import ItemGroupRepository
from repository.item_line_repository import ItemLineRepository
from repository.item_repository import ItemRepository
from repository.item_type_repository import ItemTypeRepository
from repository.location_repository import LocationRepository
from repository.warehouse_repository import WarehouseRepository
from routes.inventory_routes import InventoryRoutes
from service.inventory_service import InventoryService
from service.item_group_service import ItemGroupService
from service.item_line_service import ItemLineService
from service.item_service import ItemService
from service.item_type_service import ItemTypeService
from service.location_service import LocationService
from service.warehouse_service import WarehouseService


@pytest.fixture
def client(db_session):
    # Repositories share this connection, so closing it rolls back all test rows.
    with db_session.get_bind().connect() as connection:
        connection.begin()
        DatabaseSeeder(connection, Path(__file__).resolve().parents[3] / "data").seed()
        items = ItemService(
            ItemRepository(connection, Item),
            ItemLineService(ItemLineRepository(connection, ItemLine)),
            ItemGroupService(ItemGroupRepository(connection, ItemGroup)),
            ItemTypeService(ItemTypeRepository(connection, ItemType)),
        )
        locations = LocationService(
            LocationRepository(connection), WarehouseService(WarehouseRepository(connection))
        )
        service = InventoryService(InventoryRepository(connection, Inventory), items, locations)
        app = FastAPI()
        register_exception_handlers(app)
        app.include_router(InventoryRoutes(service).map_routes())
        with TestClient(app) as test_client:
            yield test_client


def make_body(item_id=1, location_id=1, quantity=5):
    return {"inventory": {
        "item_id": item_id, "location_id": location_id, "quantity_on_hand": quantity,
        "quantity_expected": 0, "quantity_ordered": 0, "quantity_allocated": 0,
    }}


def test_inventory_lifecycle(client):
    by_item = "/items/1/inventory"
    used = {row["location_id"] for row in client.get(by_item).json()}
    location = next(i for i in range(1, 401) if i not in used)
    body = make_body(location_id=location)
    created = client.post("/inventories/", json=body)
    assert created.status_code == 201
    row_id = created.json()["id"]
    path = f"/inventories/{row_id}"
    assert client.get(path).json() == {"id": row_id, **body["inventory"]}
    assert created.json() in client.get(by_item).json()

    body["inventory"]["quantity_on_hand"] = 12
    repeated = client.post("/inventories/", json=body)
    assert repeated.status_code == 200
    assert repeated.json() == {"id": row_id, **body["inventory"]}

    body["inventory"]["quantity_on_hand"] = 0
    assert client.put(path, json=body).status_code == 200
    assert client.get(path).json()["quantity_on_hand"] == 0
    deleted = client.delete(path)
    assert deleted.status_code == 204 and not deleted.content
    assert client.get(path).status_code == 404
    assert client.delete(path).status_code == 404
    assert client.put(path, json=body).status_code == 404


def test_inventory_pagination_and_conflicts(client):
    first = client.get("/inventories/").json()
    second = client.get("/inventories/?page=2").json()
    assert len(first) == len(second) == 20
    assert len({row["id"] for row in first + second}) == 40
    path = f"/inventories/{first[0]['id']}"
    other = first[1]
    conflict = make_body(other["item_id"], other["location_id"])
    assert client.put(path, json=conflict).status_code == 409
    assert client.get(path).json() == first[0]
    assert client.get("/inventories/?page=0").status_code == 422
    assert client.post("/inventories/", json=make_body(quantity=-1)).status_code == 422
    assert client.post("/inventories/", json=make_body(item_id=999999)).status_code == 404
    assert client.put(path, json=make_body(location_id=999999)).status_code == 404
