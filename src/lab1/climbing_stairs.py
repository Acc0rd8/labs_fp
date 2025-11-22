from src.base import Solution


class ClimbingStairsSolution(Solution):
    """
    Решение `70. Climbing Stairs`.
    """

    def __init__(self, test_case: int) -> None:
        super().__init__(test_case=test_case)
        print(self.climb_stairs(n=self._test_case))

    @staticmethod
    def climb_stairs(n: int) -> int:
        step_1: int = 1
        step_2: int = 1
        for i in range(2, n + 1):
            step_1, step_2 = step_2, step_1 + step_2

        return step_2


test = ClimbingStairsSolution(test_case=2)
