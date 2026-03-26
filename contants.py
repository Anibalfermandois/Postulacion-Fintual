from enum import Enum
# class Currency(Enum):
#     CLP='CLP'
#     USD='USD'


class Ticker(Enum):
    Meta = "META"
    Apple = "AAPL"
    Tesla = "TSLA"
    Nvidia = "NVDA"

    def __repr__(self):
        return self.value
