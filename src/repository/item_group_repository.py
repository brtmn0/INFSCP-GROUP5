from entity.item_group import ItemGroup
from repository.base_repository import BaseRepository
from repository.interface.item_group_repository_interface import ItemGroupRepositoryInterface


class ItemGroupRepository(BaseRepository[ItemGroup], ItemGroupRepositoryInterface):
    pass