import unittest
from services import discriminant, solution, vote


class TestDiscriminant(unittest.TestCase):
    def test_disciminant_equal_0(self):
        self.assertEqual(discriminant(1, 2, 1), 0)
        self.assertEqual(discriminant(2, 4, 2), 0)
        self.assertEqual(discriminant(3, -6, 3), 0)

    def test_disciminant_more_0(self):
        self.assertEqual(discriminant(1, 3, 1), 5)
        self.assertEqual(discriminant(1, 0, -4), 16)

    def test_disciminant_less_0(self):
        self.assertEqual(discriminant(1, 0, 4), -16)
        self.assertEqual(discriminant(2, 2, 3), -20)


class TestSolution(unittest.TestCase):
    def test_solution(self):
        self.assertEqual(solution(1, 8, 15), (-3.0, -5.0))
        self.assertEqual(solution(1, -13, 12), (12.0, 1.0))
        self.assertEqual(solution(-4, 28, -49), 3.5)


class TestVotes(unittest.TestCase):
    def test_votes(self):
        self.assertEqual(vote([1, 1, 1, 2, 3]), 1)
        self.assertEqual(vote([1, 2, 3, 2, 2]), 2)


if __name__ == "__main__":
    unittest.main()
