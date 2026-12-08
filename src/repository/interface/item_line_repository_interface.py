from abc import ABC

from entity.item_line import ItemLine
from repository.interface.base_repository_interface import BaseRepositoryInterface


class ItemLineRepositoryInterface(BaseRepositoryInterface[ItemLine], ABC):
    pass
