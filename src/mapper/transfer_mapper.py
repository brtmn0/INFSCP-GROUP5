from dto.transfer.transfer_response import TransferResponse
from entity.transfer import Transfer


class TransferMapper:

    @staticmethod
    def to_dto(transfer: Transfer) -> TransferResponse:
        return TransferResponse(
            id=transfer.id,
            from_location_id=transfer.from_location_id,
            to_location_id=transfer.to_location_id,
            transfer_status=transfer.transfer_status,
            created_at=transfer.created_at,
            updated_at=transfer.updated_at,
        )
