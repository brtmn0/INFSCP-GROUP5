from abc import ABC

from entity.transfer import Transfer
from repository.interface.base_repository_interface import BaseRepositoryInterface


class TransferRepositoryInterface(BaseRepositoryInterface[Transfer], ABC):
    pass
