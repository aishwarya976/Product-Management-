from pydantic import BaseModel
from typing import List

class Product(BaseModel):
    id:int
    pr_name:str
    cost:int
    quantity:int

db: list[Product] = [
    Product(
        id=1,
        pr_name="shampoo",
        cost=350,
        quantity=30
    ),

    Product(
        id=2,
        pr_name="towel",
        cost=200,
        quantity=20
    ),

    Product(
        id=3,
        pr_name="toothpaste",
        cost=150,
        quantity=70
    ),

    Product(
        id=4,
        pr_name="brush",
        cost=70,
        quantity=50
    ),

    Product(
        id=5,
        pr_name="bottle",
        cost=200,
        quantity=20
    )
]