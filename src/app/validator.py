from typing import Any
from pydantic import ValidationError
from app.schemas import Order


def validate_orders(rows: list[dict[str, Any]]) -> tuple[list[Order], list[dict[str, Any]]]:
    valid_orders: list[Order] = []
    errors: list[dict[str, Any]] = []

    for index, row in enumerate(rows):
        try:
            valid_orders.append(Order(**row))
        except ValidationError as exc:
            first_err = exc.errors()[0]
            errors.append(
                {
                    "row_index": index,
                    "field": ".".join(str(x) for x in first_err.get("loc", [])),
                    "reason": first_err.get("msg", "Invalid record"),
                    "row": row,
                }
            )

    return valid_orders, errors