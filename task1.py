import unittest
from services import discriminant, solution, vote


class TestDiscriminant(unittest.TestCase):
    def test_disciminant_equal_0(self):
        test_cases = [
            (1, 2, 1, 0),
            (2, 4, 2, 0),
            (3, -6, 3, 0),
        ]
        for a, b, c, expected in test_cases:
            with self.subTest(a=a, b=b, c=c):
                self.assertEqual(discriminant(a, b, c), expected)

    def test_disciminant_more_0(self):
        test_cases = [
            (1, 3, 1, 5),
            (1, 0, -4, 16),
        ]
        for a, b, c, expected in test_cases:
            with self.subTest(a=a, b=b, c=c):
                self.assertEqual(discriminant(a, b, c), expected)

    def test_disciminant_less_0(self):
        test_cases = [
            (1, 0, 4, -16),
            (2, 2, 3, -20),
        ]
        for a, b, c, expected in test_cases:
            with self.subTest(a=a, b=b, c=c):
                self.assertEqual(discriminant(a, b, c), expected)


class TestSolution(unittest.TestCase):
    def test_solution(self):
        test_cases = [
            (1, 8, 15, (-3.0, -5.0)),
            (1, -13, 12, (12.0, 1.0)),
            (-4, 28, -49, 3.5),
        ]
        for a, b, c, expected in test_cases:
            with self.subTest(a=a, b=b, c=c):
                self.assertEqual(solution(a, b, c), expected)


class TestVotes(unittest.TestCase):
    def test_votes(self):
        test_cases = [
            ([1, 1, 1, 2, 3], 1),
            ([1, 2, 3, 2, 2], 2),
        ]
        for votes, expected in test_cases:
            with self.subTest(votes=votes):
                self.assertEqual(vote(votes), expected)


if __name__ == "__main__":
    unittest.main()
    