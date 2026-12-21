name: str = "Aarav"
age: int = 24
price: float = 199.50
is_active: bool = True

# Function type hints: takes (str, float) -> returns str
def greet(user_name: str, price: float):
    return f"Hi {user_name}, your amount is {price}."

print(greet(name, price))