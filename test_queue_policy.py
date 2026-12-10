import unittest

from queue_policy import retry_delay_seconds


class RetryPolicyTest(unittest.TestCase):
    def test_schedule_and_exhaustion(self):
        self.assertEqual([retry_delay_seconds(n) for n in (1, 2, 3)], [7, 14, None])

    def test_invalid_attempt(self):
        with self.assertRaises(ValueError):
            retry_delay_seconds(0)
