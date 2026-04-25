import os
import importlib
import unittest


class TestConfig(unittest.TestCase):
    def setUp(self):
        self._old_env = dict(os.environ)

    def tearDown(self):
        os.environ.clear()
        os.environ.update(self._old_env)

    def test_max_history_defaults_on_invalid(self):
        os.environ["MAX_HISTORY"] = "not-an-int"
        cfg = importlib.reload(importlib.import_module("core.config")).config
        self.assertEqual(cfg.MAX_HISTORY, 5)

    def test_timeout_defaults_on_invalid(self):
        os.environ["OLLAMA_TIMEOUT_SEC"] = "nope"
        cfg = importlib.reload(importlib.import_module("core.config")).config
        self.assertEqual(cfg.OLLAMA_TIMEOUT_SEC, 300)


if __name__ == "__main__":
    unittest.main()
