from models import Porfolio,Stock
from contants import Ticker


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
