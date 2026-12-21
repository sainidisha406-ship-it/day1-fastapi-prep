from pydantic import BaseModel, Field, ValidationError, field_validator


class Order(BaseModel):
    order_id: int
    customer_name: str
    amount: float = Field(gt=0)

    @field_validator("customer_name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Customer name cannot be empty")
        return cleaned


incoming_orders = [
    {"order_id": 10, "customer_name": "  Ananya  ", "amount": "1200.50"},
    {"order_id": 11, "customer_name": "   ", "amount": 500},
    {"order_id": "abc", "customer_name": "Kabir", "amount": 300},
    {"order_id": 12, "customer_name": "Meera", "amount": 0},
]

valid_orders = []
bad_orders = []

for row in incoming_orders:
    try:
        order = Order(**row)
        valid_orders.append(order)
    except ValidationError as e:
        bad_orders.append((row, e))

print(f"Valid ({len(valid_orders)}):", valid_orders)
print(f"Rejected ({len(bad_orders)}):")
for row, err in bad_orders:
    print("  Row:", row)
    print("  Why:", err.errors()[0]["msg"])