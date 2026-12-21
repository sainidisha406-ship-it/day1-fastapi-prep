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