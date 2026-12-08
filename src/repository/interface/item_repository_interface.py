from abc import ABC

from entity.item import Item
from repository.interface.base_repository_interface import BaseRepositoryInterface


class ItemRepositoryInterface(BaseRepositoryInterface[Item], ABC):
    pass