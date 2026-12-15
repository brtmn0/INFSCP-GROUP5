import os
from contextlib import asynccontextmanager
from pathlib import Path

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from sqlalchemy import create_engine

from database_seeder import DatabaseSeeder
from entity.base import Base
from entity.inventory import Inventory
from entity.item import Item
from entity.item_group import ItemGroup
from entity.item_line import ItemLine
from entity.item_type import ItemType
from exceptions.exception_handlers import register_exception_handlers
from repository.inventory_repository import InventoryRepository
from repository.interface.item_group_repository_interface import ItemGroupRepositoryInterface
from repository.interface.item_line_repository_interface import ItemLineRepositoryInterface
from repository.interface.item_repository_interface import ItemRepositoryInterface
from repository.interface.item_type_repository_interface import ItemTypeRepositoryInterface
from repository.interface.location_repository_interface import LocationRepositoryInterface
from repository.interface.warehouse_repository_interface import WarehouseRepositoryInterface
from repository.item_group_repository import ItemGroupRepository
from repository.item_line_repository import ItemLineRepository
from repository.item_repository import ItemRepository
from repository.item_type_repository import ItemTypeRepository
from repository.location_repository import LocationRepository
from repository.warehouse_repository import WarehouseRepository
from routes.abstract_route import AbstractRoute
from routes.inventory_routes import InventoryRoutes
from routes.item_group_routes import ItemGroupRoutes
from routes.item_line_routes import ItemLineRoutes
from routes.item_routes import ItemRoutes
from routes.item_type_routes import ItemTypeRoutes
from routes.location_routes import LocationRoutes
from routes.warehouse_routes import WarehouseRoutes
from service.interface.item_group_service_interface import ItemGroupServiceInterface
from service.interface.item_line_service_interface import ItemLineServiceInterface
from service.interface.item_service_interface import ItemServiceInterface
from service.interface.item_type_service_interface import ItemTypeServiceInterface
from service.interface.location_service_interface import LocationServiceInterface
from service.interface.warehouse_service_interface import WarehouseServiceInterface
from service.inventory_service import InventoryService
from service.item_group_service import ItemGroupService
from service.item_line_service import ItemLineService
from service.item_service import ItemService
from service.item_type_service import ItemTypeService
from service.location_service import LocationService
from service.warehouse_service import WarehouseService

# reads the variables from the .env file in the root of the project
load_dotenv()

CONNECTION_STRING = (
    f"postgresql+psycopg://{os.environ['DB_USER']}:{os.environ['DB_PASSWORD']}"
    f"@{os.environ['DB_HOST']}:{os.environ['DB_PORT']}/{os.environ['DB_NAME']}"
)

engine = create_engine(CONNECTION_STRING)

warehouse_repository: WarehouseRepositoryInterface = WarehouseRepository(engine)
item_type_repository: ItemTypeRepositoryInterface = ItemTypeRepository(engine, ItemType)
item_group_repository: ItemGroupRepositoryInterface = ItemGroupRepository(engine, ItemGroup)
item_line_repository: ItemLineRepositoryInterface = ItemLineRepository(engine, ItemLine)
item_repository: ItemRepositoryInterface = ItemRepository(engine, Item)
location_repository: LocationRepositoryInterface = LocationRepository(engine)
inventory_repository = InventoryRepository(engine, Inventory)

warehouse_service: WarehouseServiceInterface = WarehouseService(warehouse_repository)
item_type_service: ItemTypeServiceInterface = ItemTypeService(item_type_repository)
item_group_service: ItemGroupServiceInterface = ItemGroupService(item_group_repository)
item_line_service: ItemLineServiceInterface = ItemLineService(item_line_repository)
item_service: ItemServiceInterface = ItemService(item_repository, item_line_service, item_group_service, item_type_service)
location_service: LocationServiceInterface = LocationService(location_repository, warehouse_service)

inventory_service = InventoryService(inventory_repository, item_service, location_service)

routes: list[AbstractRoute] = [
    InventoryRoutes(inventory_service),
    LocationRoutes(location_service),
    WarehouseRoutes(warehouse_service),
    ItemTypeRoutes(item_type_service),
    ItemGroupRoutes(item_group_service),
    ItemLineRoutes(item_line_service),
    ItemRoutes(item_service),
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    data_folder = Path(__file__).resolve().parents[1] / "data"
    if data_folder.is_dir() and os.getenv("SEED_DATA", "true").lower() == "true":
        DatabaseSeeder(engine, data_folder).seed()
    else:
        Base.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)
register_exception_handlers(app)

for route in routes:
    app.include_router(route.map_routes())


if __name__ == "__main__":
    uvicorn.run(app, host=os.environ["API_HOST"], port=int(os.environ["API_PORT"]))
