from datetime import datetime
from dataclasses import dataclass

@dataclass(frozen=True)
class MarketDataPoint:
    timestamp: datetime
    symbol: str
    price: float

class Order:
    def __init__(self, symbol: str, quantity: int, price: float, status: str):
        self.symbol = symbol
        self.quantity = quantity
        self.price = price
        self.status = status
    
    def validate(self):
        if self.quantity is None or self.price is None:
            raise OrderError("Order missing quantity or price")
        if self.quantity == 0:
            raise OrderError("Order quantity cannot be zero")
        if self.quantity < 0:
            raise OrderError("Order quantity cannot be negative")
        if self.price <= 0:
            raise OrderError("Order price must be positive")

class OrderError(Exception):
    pass

class ExecutionError(Exception):
    pass