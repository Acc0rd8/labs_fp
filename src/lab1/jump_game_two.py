from typing import List

from src.base import Solution


class JumpGameTwoSolution(Solution):
    """
    Решение для `45. Jump Game II`.
    """

    def __init__(self, test_case: List[int]) -> None:
        super().__init__(test_case=test_case)
        print(self.jump(nums=self._test_case))

    @staticmethod
    def jump(nums: List[int]) -> int:
        n: int = len(nums)
        if n <= 1:
            return 0

        jumps: int = 0
        current_max: int = 0
        next_max: int = 0

        for index in range(n - 1):
            next_max = max(next_max, index + nums[index])

            if index == current_max:
                jumps += 1
                current_max = next_max

            if current_max >= n - 1:
                break

        return jumps


test = JumpGameTwoSolution(test_case=[2, 3, 1, 1, 4])
