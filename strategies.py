from abc import ABC, abstractmethod
from models import MarketDataPoint

class Strategy(ABC):
    @abstractmethod
    def generate_signals(self, tick: MarketDataPoint) -> list:
        pass

class MovingAverageCrossoverStrategy(Strategy):
    def __init__(self, short_window=20, long_window=50):
        self._short_window = short_window
        self._long_window = long_window
        self._prices = []

    def generate_signals(self, tick):
        self._prices.append(tick.price)
        
        if len(self._prices) < self._long_window:
            return 0
        
        else:
            short_moving_avg = sum(self._prices[-1*self._short_window:]) / self._short_window
            long_moving_avg = sum(self._prices[-1*self._long_window:]) / self._long_window

            if short_moving_avg > long_moving_avg:
                return 1
            elif short_moving_avg == long_moving_avg:
                return 0
            else:
                return -1

class MomentumStrategy(Strategy):
    def __init__(self, lookback=20):
        self._lookback = lookback
        self._prices = []

    def generate_signals(self, tick):
        self._prices.append(tick.price)
        
        if len(self._prices) < self._lookback:
            return 0
        
        else:
            lookback_average = sum(self._prices[-1*self._lookback:]) / self._lookback

            if tick.price > lookback_average:
                return 1
            elif tick.price == lookback_average:
                return 0
            else:
                return -1

