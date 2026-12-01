import unittest

from a.converter import convert as convert_a
from a.test_converter import RecordingExecutor, cases
from b.converter import convert as convert_b


class ComparisonTests(unittest.TestCase):
    def test_exact_calls_match_between_a_and_b(self):
        for format_name, filename, expected, _ in cases():
            with self.subTest(format_name=format_name, filename=filename):
                recorder_a = RecordingExecutor()
                recorder_b = RecordingExecutor()
                convert_a(format_name, filename, recorder_a)
                convert_b(format_name, filename, recorder_b)
                self.assertEqual(recorder_a.calls, [expected])
                self.assertEqual(recorder_a.calls, recorder_b.calls)

    def test_unknown_format_produces_no_calls_in_either_version(self):
        for convert in (convert_a, convert_b):
            executor = RecordingExecutor()
            with self.assertRaises(KeyError):
                convert("desconocido", "nota.txt", executor)
            self.assertEqual(executor.calls, [])
