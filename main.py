import profile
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


        allocation_names=set(self.allocated_stocks.keys())
        stock_names=set(self.stocks.keys())
        if not allocation_names.issubset(stock_names):
            
            raise Exception(f'Expecting to buy/sell stock we havent encountered. Add it to Portfolio.stocks with amount=0. \nMissing: {allocation_names-stock_names}')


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


def case1():
    print("Case 1: Example")
    print("------")

    port = Porfolio()
    port.add_stock_position(Stock(Ticker.Meta, 100, 2))
    port.add_stock_position(Stock(Ticker.Meta, 100, 4))
    port.add_stock_position(Stock(Ticker.Apple, 150, 1))
    port.upsert_stock_allocation(Ticker.Meta, 0.4)
    port.upsert_stock_allocation(Ticker.Apple, 0.6)

    print(port)

    info = port.rebalance_check()
    print(info)


def case2():
    print("Case 2: Multiple stocks")
    print("------")

    port = Porfolio()
    port.add_stock_position(Stock(Ticker.Meta, 100, 4))
    port.add_stock_position(Stock(Ticker.Meta, 100, 3))
    port.add_stock_position(Stock(Ticker.Apple, 150, 1))
    port.add_stock_position(Stock(Ticker.Nvidia, 50, 1))
    port.upsert_stock_allocation(Ticker.Meta, 0.33)
    port.upsert_stock_allocation(Ticker.Apple, 0.33)
    port.upsert_stock_allocation(Ticker.Nvidia, 0.34)

    print(port)

    info = port.rebalance_check()
    print(info)


def case3():
    print("Case 3: Update price and rebalance")
    print("------")

    port = Porfolio()
    port.add_stock_position(Stock(Ticker.Meta, 100, 2))
    port.add_stock_position(Stock(Ticker.Apple, 200, 1))
    port.upsert_stock_allocation(Ticker.Meta, 0.5)
    port.upsert_stock_allocation(Ticker.Apple, 0.5)

    print(port)

    info = port.rebalance_check()
    assert info == {}
    print(info)

    port.stocks[Ticker.Apple].current_price(100)

    info = port.rebalance_check()
    print(info)


def case4():
    print("Case 4: Missing Stock for allocation")
    print("------")

    port = Porfolio()
    port.add_stock_position(Stock(Ticker.Meta, 100, 2))
    port.upsert_stock_allocation(Ticker.Meta, 0.5)
    port.upsert_stock_allocation(Ticker.Apple, 0.5)

    print(port)
    try:
        info = port.rebalance_check()
    except Exception as e:
        print(e)



case1()
print("\n########\n")
case2()
print("\n########\n")
case3()
print("\n########\n")
case4()
