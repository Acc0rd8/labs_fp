from typing import List

from src.base import Solution


class BuyAndSellStockTwoSolution(Solution):
    """
    Решение `122. Best Time to Buy and Sell Stock II`.
    """

    def __init__(self, test_case: List[int]) -> None:
        super().__init__(test_case=test_case)
        print(self.max_profit(prices=self._test_case))

    @staticmethod
    def max_profit(prices: List[int]) -> int:
        max_profit: int = 0

        for index in range(len(prices) - 1):
            if prices[index] < prices[index + 1]:
                max_profit += prices[index + 1] - prices[index]

        return max_profit


test = BuyAndSellStockTwoSolution(test_case=[7, 1, 5, 3, 6, 4])
