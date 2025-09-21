from data_loader import load_market_data_from_csv
from strategies import MomentumStrategy, MovingAverageCrossoverStrategy
from engine import StrategyExecutor, Portfolio
from reporting import generate_markdown_report, total_return, sharpe_ratio, max_drawdown, periodic_returns

def main():
    market_data = load_market_data_from_csv('./data/market_data.csv')

    momentum_executor = StrategyExecutor()
    moving_avg_executor = StrategyExecutor()

    momentum_executor.execute(strategy=MomentumStrategy(20), data=market_data)
    moving_avg_executor.execute(strategy=MovingAverageCrossoverStrategy(20,50), data=market_data)

    momentum_portfolio = Portfolio()
    moving_avg_portfolio = Portfolio()

    momentum_portfolio.execute_orders(momentum_executor.return_orders())
    moving_avg_portfolio.execute_orders(moving_avg_executor.return_orders())

    print("Momentum Strategy Performance:")
    generate_markdown_report(momentum_portfolio, momentum_executor.return_orders())

    print("\nMoving Average Crossover Strategy Performance:")
    generate_markdown_report(moving_avg_portfolio, moving_avg_executor.return_orders())
