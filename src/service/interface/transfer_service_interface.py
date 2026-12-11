from abc import ABC, abstractmethod

from dto.transfer.transfer_request import TransferRequest
from entity.transfer import Transfer


class TransferServiceInterface(ABC):

    @abstractmethod
    def get_all_transfers(self, page: int) -> list[Transfer]:
        pass

    @abstractmethod
    def get_transfer_by_id(self, transfer_id: int) -> Transfer:
        pass

    @abstractmethod
    def create_transfer(self, transfer_request: TransferRequest) -> Transfer:
        pass

    @abstractmethod
    def update_transfer(self, transfer_id: int, transfer_request: TransferRequest) -> Transfer:
        pass

    @abstractmethod
    def delete_transfer(self, transfer_id: int) -> bool:
        pass
