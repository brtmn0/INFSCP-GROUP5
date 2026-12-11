from typing import Annotated, List

from fastapi import APIRouter, Body, Path, Query

from dto.error_response import ErrorResponse
from dto.transfer.transfer_request import TransferRequest
from dto.transfer.transfer_response import TransferResponse
from mapper.transfer_mapper import TransferMapper
from routes.abstract_route import AbstractRoute
from service.interface.transfer_service_interface import TransferServiceInterface


class TransferRoutes(AbstractRoute):

    def __init__(self, transfer_service: TransferServiceInterface):
        self.__transfer_service = transfer_service
        self.__router = APIRouter(prefix="/transfers", tags=["transfers"])

    def map_routes(self) -> APIRouter:
        self.__router.add_api_route(
            "/",
            self.__get_all_transfers,
            methods=["GET"],
            summary="Get all transfers.",
            response_description="A paginated list of transfers.",
        )
        self.__router.add_api_route(
            "/{transfer_id}",
            self.__get_transfer_by_id,
            methods=["GET"],
            summary="Get a transfer by id.",
            response_description="The requested transfer.",
            responses={404: {"model": ErrorResponse, "description": "Transfer not found."}},
        )
        self.__router.add_api_route(
            "/",
            self.__create_transfer,
            methods=["POST"],
            status_code=201,
            summary="Create a new transfer.",
            response_description="The newly created transfer.",
            responses={404: {"model": ErrorResponse, "description": "Location not found."}},
        )
        self.__router.add_api_route(
            "/{transfer_id}",
            self.__update_transfer,
            methods=["PUT"],
            summary="Update a transfer.",
            response_description="The updated transfer.",
            responses={
                404: {
                    "model": ErrorResponse,
                    "description": "Transfer or location not found.",
                }
            },
        )
        self.__router.add_api_route(
            "/{transfer_id}",
            self.__delete_transfer,
            methods=["DELETE"],
            status_code=204,
            summary="Delete a transfer.",
            response_description="The transfer was deleted.",
            responses={404: {"model": ErrorResponse, "description": "Transfer not found."}},
        )
        return self.__router

    def __get_all_transfers(
        self,
        page: Annotated[int, Query(description="Page number", ge=1)] = 1,
    ) -> List[TransferResponse]:
        transfers = self.__transfer_service.get_all_transfers(page)
        return [TransferMapper.to_dto(transfer) for transfer in transfers]

    def __get_transfer_by_id(
        self,
        transfer_id: Annotated[int, Path(description="Id of the transfer", ge=1)],
    ) -> TransferResponse:
        transfer = self.__transfer_service.get_transfer_by_id(transfer_id)
        return TransferMapper.to_dto(transfer)

    def __create_transfer(
        self,
        transfer: Annotated[
            TransferRequest,
            Body(description="The requested new transfer object", embed=True),
        ],
    ) -> TransferResponse:
        new_transfer = self.__transfer_service.create_transfer(transfer)
        return TransferMapper.to_dto(new_transfer)

    def __update_transfer(
        self,
        transfer_id: Annotated[int, Path(description="Id of the transfer", ge=1)],
        transfer: Annotated[
            TransferRequest,
            Body(description="The new values of the transfer", embed=True),
        ],
    ) -> TransferResponse:
        updated_transfer = self.__transfer_service.update_transfer(transfer_id, transfer)
        return TransferMapper.to_dto(updated_transfer)

    def __delete_transfer(
        self,
        transfer_id: Annotated[int, Path(description="Id of the transfer", ge=1)],
    ) -> None:
        self.__transfer_service.delete_transfer(transfer_id)
