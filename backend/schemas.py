from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MenuItemCreate(BaseModel):
    name: str
    description: Optional[str] = ""
    price: float
    category: Optional[str] = "Main"

class MenuItem(MenuItemCreate):
    id: int
    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    item_name: str
    quantity: int = 1
    total_price: float

class Order(OrderCreate):
    id: int
    status: str
    created_at: datetime
    class Config:
        from_attributes = True
