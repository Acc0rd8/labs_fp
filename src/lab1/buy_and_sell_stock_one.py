from typing import List

from src.base import Solution


class BuyAndSellStockOneSolution(Solution):
    """
    Решение `121. Best Time to Buy and Sell Stock`.
    """

    def __init__(self, test_case: List[int]) -> None:
        super().__init__(test_case=test_case)
        print(self.max_profit(prices=self._test_case))

    @staticmethod
    def max_profit(prices: List[int]) -> int:
        if not prices:
            return 0

        min_price: int = prices[0]
        max_profit: int = 0

        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price

        return max_profit


test = BuyAndSellStockOneSolution(test_case=[7, 1, 5, 3, 6, 4])
