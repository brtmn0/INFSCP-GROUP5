from entity.item_type import ItemType
from repository.base_repository import BaseRepository
from repository.interface.item_type_repository_interface import ItemTypeRepositoryInterface


class ItemTypeRepository(BaseRepository[ItemType], ItemTypeRepositoryInterface):
    pass