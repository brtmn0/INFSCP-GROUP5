from exceptions.not_found_error import NotFoundError


class TransferNotFoundError(NotFoundError):
    def __init__(self, transfer_id: int):
        super().__init__("Transfer", transfer_id)
