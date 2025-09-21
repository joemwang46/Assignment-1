from models import Order, OrderError, ExecutionError

class StrategyExecutor:
    def __init__(self, signal_list=None, order_list=None):
        self._signal_list = signal_list or []
        self._order_list = order_list or []

    def execute(self, strategy, data=None) -> list:
        if data is None:
            data = []
        signals = []

        for datapoint in data:
            try:
                signal = strategy.generate_signals(datapoint)
            except Exception as e:
                print(f"Strategy error at {datapoint.timestamp}: {e}")
                continue

            if signal == 1:
                signals.append(("BUY", datapoint.symbol, 1, datapoint.price))
            elif signal == -1:
                signals.append(("SELL", datapoint.symbol, 1, datapoint.price))
            else:
                signals.append(("HOLD", datapoint.symbol, 1, datapoint.price))
    
        self._signal_list = signals
        return signals
    
    def return_orders(self):
        orders = []
        for signal in self._signal_list:
            try:
                order = Order(signal[1], signal[2], signal[3], signal[0])
                order.validate()
                orders.append(order)
            except OrderError as oe:
                print(f"OrderError for {signal[1]}: {oe}")
            except Exception as e:
                print(f"Unexpected error creating order for {signal[1]}: {e}")

        self._order_list = orders
        return orders        


class Portfolio:
    def __init__(self, positions=None, cash=10000.0):
        self.positions = positions or {}
        self.cash = cash

    def execute_orders(self, orders=None):
        if orders is None:
            orders = []
        
        for order in orders:
            try:
                if order.status == "BUY":
                    if self.cash < order.price:
                        pass
                    pos = self.positions.get(order.symbol, {"quantity": 0, "avg_price": 0.0})
                    new_qty = pos["quantity"] + order.quantity
                    pos["avg_price"] = order.price
                    pos["quantity"] = new_qty
                    self.positions[order.symbol] = pos
                    self.cash -= order.price * order.quantity

                elif order.status == "SELL":
                    pos = self.positions.get(order.symbol, {"quantity": 0, "avg_price": 0.0})
                    if pos["quantity"] <= 0:
                        pass
                    pos["quantity"] -= order.quantity
                    self.positions[order.symbol] = pos
                    self.cash += order.price * order.quantity

            except ExecutionError as ee:
                print(f"ExecutionError: {ee}")
            except Exception as e:
                print(f"Unexpected error executing order {order}: {e}")

    def return_portfolio_value(self):
        value = self.cash
        for symbol in self.positions:
            value += self.positions[symbol]['quantity'] * self.positions[symbol]['avg_price']
        return value
