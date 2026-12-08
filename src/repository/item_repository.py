from entity.item import Item
from repository.base_repository import BaseRepository
from repository.interface.item_repository_interface import ItemRepositoryInterface


class ItemRepository(BaseRepository[Item], ItemRepositoryInterface):
    pass