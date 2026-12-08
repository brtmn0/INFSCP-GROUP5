from abc import ABC

from entity.item_group import ItemGroup
from repository.interface.base_repository_interface import BaseRepositoryInterface


class ItemGroupRepositoryInterface(BaseRepositoryInterface[ItemGroup], ABC):
    pass
