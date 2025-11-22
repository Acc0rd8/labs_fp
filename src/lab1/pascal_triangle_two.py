from typing import List

from src.base import Solution


class PascalTriangleTwoSolution(Solution):
    """
    Решение `119. Pascal's Triangle II`.
    """

    def __init__(self, test_case: int) -> None:
        super().__init__(test_case=test_case)
        print(self.get_row(row_index=self._test_case))

    @staticmethod
    def get_row(row_index: int) -> List[int]:
        row: List[int] = [1]

        index: int = 0
        next_row: List[int] = list()
        if row_index:
            while True:
                if index == 0:
                    next_row.append(row[index])
                    index += 1
                elif index == len(row):
                    next_row.append(row[-1])
                    row = next_row
                    next_row = list()
                    index = 0

                    if len(row) == row_index + 1:
                        break
                else:
                    next_row.append(row[index - 1] + row[index])
                    index += 1

        return row


test = PascalTriangleTwoSolution(test_case=2)
