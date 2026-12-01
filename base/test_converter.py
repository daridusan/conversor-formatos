import unittest

from .converter import convert


class RecordingExecutor:
    def __init__(self):
        self.calls = []

    def __call__(self, arguments):
        self.calls.append(list(arguments))
        return "conversion simulada"


class ConverterTests(unittest.TestCase):
    def test_simple_filename(self):
        executor = RecordingExecutor()
        result = convert("luma", "nota.txt", executor)
        self.assertEqual(result, "conversion simulada")
        self.assertEqual(executor.calls, [["luma-convert", "--encode", "nota.txt"]])
