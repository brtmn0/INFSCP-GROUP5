from dto.item.item_response import ItemResponse
from entity.item import Item


class ItemMapper:

    @staticmethod
    def to_dto(entity: Item) -> ItemResponse:
        return ItemResponse(
            id=entity.id,
            code=entity.code,
            description=entity.description,
            barcode=entity.barcode,
            model_number=entity.model_number,
            commodity_code=entity.commodity_code,
            unit_weight=entity.unit_weight,
            item_line_id=entity.item_line_id,
            item_group_id=entity.item_group_id,
            item_type_id=entity.item_type_id,
            min_purchase_qty=entity.min_purchase_qty,
            case_size=entity.case_size,
            packaging_type=entity.packaging_type,
            order_multiple=entity.order_multiple,
            # supplier_id=entity.supplier_id,
            supplier_sku=entity.supplier_sku,
        )
