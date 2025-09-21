from engine import Portfolio
import numpy as np
import matplotlib.pyplot as plt
import os

def total_return(portfolio):
    starting_value = portfolio.cash
    ending_value = portfolio.return_portfolio_value()
    return (starting_value - ending_value) / starting_value

def periodic_returns(portfolio, orders):
    returns = []
    portfoio_copy = Portfolio(positions=portfolio.positions.copy(), cash=portfolio.cash)

    for i in range(len(orders)):
        portfoio_copy.execute_orders(orders[:i+1])
        returns.append(portfoio_copy.return_portfolio_value())

        portfoio_copy = Portfolio(positions=portfolio.positions.copy(), cash=portfolio.cash)

    return returns

def sharpe_ratio(portfolio, orders, risk_free_rate=0.01):
    returns = periodic_returns(portfolio, orders)
    excess_returns = [r - risk_free_rate for r in returns]

    if np.std(excess_returns) == 0:
        return 0.0

    return np.mean(excess_returns) / np.std(excess_returns) * np.sqrt(252)

def max_drawdown(portfolio, orders):
    returns = periodic_returns(portfolio, orders)
    peak = returns[0]
    max_dd = 0.0

    for r in returns:
        if r > peak:
            peak = r
        dd = (peak - r) / peak
        if dd > max_dd:
            max_dd = dd

    return max_dd

def generate_markdown_report(portfolio, orders):

    returns = periodic_returns(portfolio, orders)

    report = f"# Portfolio Report\n\n"
    report += f"## Total Return: {total_return(portfolio):.2%}\n"
    report += f"## Sharpe Ratio: {sharpe_ratio(portfolio, orders):.2f}\n"
    report += f"## Max Drawdown: {max_drawdown(portfolio, orders):.2%}\n"

    print(report)

    plt.figure(figsize=(10, 4))
    plt.plot(returns)
    plt.title("Periodic Portfolio Returns")
    plt.xlabel("Period")
    plt.ylabel("Portfolio Value")
    plot_path = "periodic_returns.png"
    plt.savefig(plot_path)
    plt.show()
    return