from dataclasses import dataclass, field
from contants import Ticker

@dataclass
class Stock:
    name: Ticker
    price: float  # Ojo con floating point error
    amount: float

    def current_price(self, lastest_price: float):
        print(
            f"updating {self.name.value} from ${self.price} to ${lastest_price}. ∆=${lastest_price - self.price}"
        )
        self.price = lastest_price

    @property
    def total_position(self):
        return self.amount * self.price


@dataclass
class Porfolio:
    stocks: dict[Ticker, Stock] = field(default_factory=dict)
    allocated_stocks: dict[Ticker, float] = field(default_factory=dict)

    @property
    def current_value(self) -> float:
        return sum(stock.total_position for stock in self.stocks.values())

    def rebalance_check(self) -> dict[Ticker, float]:
        adjustments_to_make: dict[Ticker, float] = {}


        # Check if we know all the stocks we need to buy
        allocation_names=set(self.allocated_stocks.keys())
        stock_names=set(self.stocks.keys())
        if not allocation_names.issubset(stock_names):
            raise Exception(f'Expecting to buy/sell stock we havent encountered. Add it to Portfolio.stocks with amount=0. \nMissing: {allocation_names-stock_names}')

        # allocations should sum to 100%
        if not 0.99<sum(self.allocated_stocks.values())<1:
            raise Exception(f'Allocations should sum to 100%. Found: {sum(self.allocated_stocks.values())}')

        for stock in self.stocks.values():
            target_percentage = self.allocated_stocks[stock.name]
            if not (0 < target_percentage < 1):
                raise Exception(
                    f'Found "out of bounds" percentage on Portfolio from allocated stock: {stock.name}'
                )

            target_amount = self.current_value * target_percentage / stock.price

            if target_amount < 0:
                raise Exception(
                    f'Found "out of bounds" amount on Portfolio from Stock: {stock.name}'
                )

            match target_amount - stock.amount:
                case delta if delta > 0:
                    print(
                        f"Should buy {delta:.3f} amount = ${delta * stock.price:.3f} of {stock.name}"
                    )
                    adjustments_to_make[stock.name] = delta
                case delta if delta < 0:
                    print(
                        f"Should sell {delta:.3f} amount = ${delta * stock.price:.3f}  of {stock.name}"
                    )
                    adjustments_to_make[stock.name] = delta
                case delta if delta == 0:
                    print(f"{stock.name.value} at target allocation, should hold")

        return adjustments_to_make

    def add_stock_position(self, new_stock: Stock) -> None:
        existing_stock = self.stocks.get(new_stock.name)
        if existing_stock:
            if existing_stock.price != new_stock.price:
                raise Exception(
                    f"Trying to add a new stock {new_stock.name} with a different price {new_stock.price} than the one already in the portfolio {existing_stock.price}"
                )
            existing_stock.amount += new_stock.amount

        else:
            self.stocks[new_stock.name] = new_stock

    def upsert_stock_allocation(self, ticker: Ticker, percentage: float) -> None:
        self.allocated_stocks[ticker] = percentage

