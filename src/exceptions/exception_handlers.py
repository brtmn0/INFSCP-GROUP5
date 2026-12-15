import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from sqlalchemy.exc import IntegrityError

from exceptions.inventory_conflict_error import InventoryConflictError
from exceptions.not_found_error import NotFoundError

# TODO: Maybe move this file to an other location, or merge it in main?

logger = logging.getLogger(__name__)


def handle_not_found(request: Request, error: NotFoundError) -> JSONResponse:
    logger.warning("%s %s -> 404: %s", request.method, request.url.path, error)

    return JSONResponse(
        status_code=404,
        content={"detail": str(error)}
    )


def handle_inventory_conflict(request: Request, error: InventoryConflictError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": str(error)})


def handle_integrity_error(request: Request, error: IntegrityError) -> JSONResponse:
    # A concurrent write can change the pair or its parents after service validation.
    diag = getattr(error.orig, "diag", None)
    if getattr(diag, "table_name", None) == "inventory":
        if diag.constraint_name == "uq_inventory_item_location":
            return JSONResponse(status_code=409, content={"detail": "Inventory pair already exists."})
        if error.orig.sqlstate == "23503":
            return JSONResponse(status_code=409, content={"detail": "Inventory requires an existing item and location."})
    raise error


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(InventoryConflictError, handle_inventory_conflict)
    app.add_exception_handler(IntegrityError, handle_integrity_error)
    app.add_exception_handler(NotFoundError, handle_not_found)
