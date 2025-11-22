from typing import Any


class Solution:
    """
    Базовый класса решения.
    """

    def __init__(self, test_case: Any) -> None:
        self._test_case = test_case
