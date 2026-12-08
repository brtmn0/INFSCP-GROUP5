from entity.item_line import ItemLine
from repository.base_repository import BaseRepository
from repository.interface.item_line_repository_interface import ItemLineRepositoryInterface


class ItemLineRepository(BaseRepository[ItemLine], ItemLineRepositoryInterface):
    pass