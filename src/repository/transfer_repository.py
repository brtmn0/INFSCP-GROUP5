from entity.transfer import Transfer
from repository.base_repository import BaseRepository
from repository.interface.transfer_repository_interface import TransferRepositoryInterface


class TransferRepository(BaseRepository[Transfer], TransferRepositoryInterface):
    pass
