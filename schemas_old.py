from pydantic import BaseModel, Field, field_validator

class Order(BaseModel):
    order_id: int
    customer_name: str
    amount: float = Field(gt=0)  # gt=0 means "greater than 0"

    # Custom validator: runs automatically to trim extra spaces
    @field_validator("customer_name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Customer name cannot be empty")
        return cleaned

# 1. Valid data (notice the extra spaces and string "450.5"!)
good_order = Order(order_id=1, customer_name="  Disha  ", amount="450.5")
print("Good order:", good_order)

# 2. Bad data (negative amount -> Pydantic will catch this)
try:
    bad_order = Order(order_id=2, customer_name="Rohan", amount=-50)
except Exception as e:
    print("\nCaught error:\n", e)