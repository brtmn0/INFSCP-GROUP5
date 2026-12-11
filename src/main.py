import os

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from sqlalchemy import create_engine

from entity.item import Item
from entity.item_group import ItemGroup
from entity.item_line import ItemLine
from entity.item_type import ItemType
from entity.transfer import Transfer
from exceptions.exception_handlers import register_exception_handlers
from repository.interface.item_group_repository_interface import ItemGroupRepositoryInterface
from repository.interface.item_line_repository_interface import ItemLineRepositoryInterface
from repository.interface.item_repository_interface import ItemRepositoryInterface
from repository.interface.item_type_repository_interface import ItemTypeRepositoryInterface
from repository.interface.location_repository_interface import LocationRepositoryInterface
from repository.interface.transfer_repository_interface import TransferRepositoryInterface
from repository.interface.warehouse_repository_interface import WarehouseRepositoryInterface
from repository.item_group_repository import ItemGroupRepository
from repository.item_line_repository import ItemLineRepository
from repository.item_repository import ItemRepository
from repository.item_type_repository import ItemTypeRepository
from repository.location_repository import LocationRepository
from repository.transfer_repository import TransferRepository
from repository.warehouse_repository import WarehouseRepository
from routes.abstract_route import AbstractRoute
from routes.item_group_routes import ItemGroupRoutes
from routes.item_line_routes import ItemLineRoutes
from routes.item_routes import ItemRoutes
from routes.item_type_routes import ItemTypeRoutes
from routes.location_routes import LocationRoutes
from routes.transfer_routes import TransferRoutes
from routes.warehouse_routes import WarehouseRoutes
from service.interface.item_group_service_interface import ItemGroupServiceInterface
from service.interface.item_line_service_interface import ItemLineServiceInterface
from service.interface.item_service_interface import ItemServiceInterface
from service.interface.item_type_service_interface import ItemTypeServiceInterface
from service.interface.location_service_interface import LocationServiceInterface
from service.interface.transfer_service_interface import TransferServiceInterface
from service.interface.warehouse_service_interface import WarehouseServiceInterface
from service.item_group_service import ItemGroupService
from service.item_line_service import ItemLineService
from service.item_service import ItemService
from service.item_type_service import ItemTypeService
from service.location_service import LocationService
from service.transfer_service import TransferService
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
transfer_repository: TransferRepositoryInterface = TransferRepository(engine, Transfer)

warehouse_repository: WarehouseRepositoryInterface = WarehouseRepository(engine)
warehouse_service: WarehouseServiceInterface = WarehouseService(warehouse_repository)
item_type_service: ItemTypeServiceInterface = ItemTypeService(item_type_repository)
item_group_service: ItemGroupServiceInterface = ItemGroupService(item_group_repository)
item_line_service: ItemLineServiceInterface = ItemLineService(item_line_repository)
item_service: ItemServiceInterface = ItemService(item_repository, item_line_service, item_group_service, item_type_service)
location_service: LocationServiceInterface = LocationService(location_repository, warehouse_service)
transfer_service: TransferServiceInterface = TransferService(transfer_repository, location_service)

routes: list[AbstractRoute] = [
    LocationRoutes(location_service),
    WarehouseRoutes(warehouse_service),
    ItemTypeRoutes(item_type_service),
    ItemGroupRoutes(item_group_service),
    ItemLineRoutes(item_line_service),
    ItemRoutes(item_service),
    TransferRoutes(transfer_service),
]

app = FastAPI()
register_exception_handlers(app)

for route in routes:
    app.include_router(route.map_routes())


if __name__ == "__main__":
    uvicorn.run(app, host=os.environ["API_HOST"], port=int(os.environ["API_PORT"]))
