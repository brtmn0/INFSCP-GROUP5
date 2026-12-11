import logging
from datetime import datetime

from dto.transfer.transfer_request import TransferRequest
from entity.transfer import Transfer
from exceptions.transfer_not_found_error import TransferNotFoundError
from repository.interface.transfer_repository_interface import TransferRepositoryInterface
from service.interface.location_service_interface import LocationServiceInterface
from service.interface.transfer_service_interface import TransferServiceInterface

logger = logging.getLogger(__name__)


class TransferService(TransferServiceInterface):

    def __init__(
        self,
        transfer_repository: TransferRepositoryInterface,
        location_service: LocationServiceInterface,
    ):
        self.__transfer_repository = transfer_repository
        self.__location_service = location_service

    def get_all_transfers(self, page: int) -> list[Transfer]:
        offset = (page - 1) * 20
        transfers = self.__transfer_repository.get_all(offset, 20)
        logger.debug("Retrieved %d transfers", len(transfers))
        return transfers

    def get_transfer_by_id(self, transfer_id: int) -> Transfer:
        transfer = self.__transfer_repository.get_by_id(transfer_id)
        if transfer is None:
            raise TransferNotFoundError(transfer_id)

        logger.debug("Retrieved transfer with id %d", transfer_id)
        return transfer

    def create_transfer(self, transfer_request: TransferRequest) -> Transfer:
        self.__check_locations_exist(transfer_request)
        new_transfer = Transfer(
            from_location_id=transfer_request.from_location_id,
            to_location_id=transfer_request.to_location_id,
            transfer_status="Scheduled",
            created_at=datetime.now(),
        )
        transfer = self.__transfer_repository.create(new_transfer)
        logger.debug("Created transfer with id %d", transfer.id)
        return transfer

    def update_transfer(self, transfer_id: int, transfer_request: TransferRequest) -> Transfer:
        existing_transfer = self.__transfer_repository.get_by_id(transfer_id)
        if existing_transfer is None:
            raise TransferNotFoundError(transfer_id)

        self.__check_locations_exist(transfer_request)
        existing_transfer.from_location_id = transfer_request.from_location_id
        existing_transfer.to_location_id = transfer_request.to_location_id

        updated_transfer = self.__transfer_repository.update(existing_transfer)
        if updated_transfer is None:
            raise TransferNotFoundError(transfer_id)

        logger.debug("Updated transfer with id %d", transfer_id)
        return updated_transfer

    def delete_transfer(self, transfer_id: int) -> bool:
        result = self.__transfer_repository.delete(transfer_id)
        if result is None or result is False:
            raise TransferNotFoundError(transfer_id)

        logger.debug("Deleted transfer with id %d", transfer_id)
        return True

    def __check_locations_exist(self, transfer_request: TransferRequest) -> None:
        self.__location_service.get_location_by_id(transfer_request.from_location_id)
        self.__location_service.get_location_by_id(transfer_request.to_location_id)
