from abc import ABC

from entity.item_type import ItemType
from repository.interface.base_repository_interface import BaseRepositoryInterface


class ItemTypeRepositoryInterface(BaseRepositoryInterface[ItemType], ABC):
    pass
